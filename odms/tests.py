from django.contrib.auth.models import AnonymousUser, User
from django.template.loader import render_to_string
from django.test import SimpleTestCase, TestCase, override_settings
from django.urls import reverse

from routers.db_routers import AuthRouter, sageodmsRouter
from .forms import OrderForm, ProductForm
from .models import Order, Product, Stkitem, Whsestk

PASSWORD = 'odms-test-pass-123'

# A fast hasher keeps the suite quick. It is only used by the tests.
FAST_HASHERS = ['django.contrib.auth.hashers.MD5PasswordHasher']

PROTECTED_URL_NAMES = [
    'index', 'home', 'orders', 'products', 'deliveries', 'transfers',
    'returns', 'disposals', 'customers', 'vehicles', 'users', 'routes',
    'reports', 'settings', 'get_help', 'customers_index',
]


@override_settings(PASSWORD_HASHERS=FAST_HASHERS)
class ModelTests(TestCase):
    def setUp(self):
        self.customer = User.objects.create_user('customer', 'customer@example.com', PASSWORD)
        self.product = Product.objects.create(name='Product A', category='Fresh', weight=2.5)

    def test_product_str(self):
        self.assertEqual(str(self.product), 'Product A-Fresh')

    def test_order_links_product_and_customer(self):
        order = Order.objects.create(
            product=self.product, customer=self.customer, order_quantity=4)
        self.assertEqual(order.product, self.product)
        self.assertEqual(order.customer, self.customer)
        self.assertIsNotNone(order.date)
        self.assertEqual(str(order), 'Product A-Fresh ordered by customer')

    def test_deleting_product_deletes_its_orders(self):
        Order.objects.create(product=self.product, customer=self.customer, order_quantity=1)
        self.product.delete()
        self.assertEqual(Order.objects.count(), 0)

    def test_erp_models_are_unmanaged(self):
        self.assertFalse(Stkitem._meta.managed)
        self.assertEqual(Stkitem._meta.db_table, 'StkItem')
        self.assertFalse(Whsestk._meta.managed)


@override_settings(PASSWORD_HASHERS=FAST_HASHERS)
class FormTests(TestCase):
    def setUp(self):
        self.product = Product.objects.create(name='Product A', category='Fresh', weight=2.5)

    def test_order_form_valid(self):
        form = OrderForm({'product': self.product.pk, 'order_quantity': 3})
        self.assertTrue(form.is_valid())

    def test_order_form_requires_product_and_positive_quantity(self):
        self.assertFalse(OrderForm({'order_quantity': 3}).is_valid())
        self.assertFalse(OrderForm({'product': self.product.pk, 'order_quantity': 0}).is_valid())
        self.assertFalse(OrderForm({'product': self.product.pk}).is_valid())

    def test_product_form_validation(self):
        self.assertTrue(ProductForm({'name': 'Product B', 'category': 'Frozen', 'weight': 1}).is_valid())
        self.assertFalse(ProductForm({'name': '', 'category': 'Frozen', 'weight': 1}).is_valid())
        self.assertFalse(ProductForm({'name': 'Product B', 'category': 'Unknown', 'weight': 1}).is_valid())
        self.assertFalse(ProductForm({'name': 'Product B', 'category': 'Frozen', 'weight': -1}).is_valid())


@override_settings(PASSWORD_HASHERS=FAST_HASHERS)
class LoginRequiredTests(TestCase):
    def test_anonymous_users_are_redirected_to_login(self):
        login_url = reverse('user-login')
        for name in PROTECTED_URL_NAMES:
            with self.subTest(url=name):
                url = reverse(name)
                response = self.client.get(url)
                self.assertRedirects(response, f'{login_url}?next={url}')

    def test_anonymous_post_does_not_create_an_order(self):
        product = Product.objects.create(name='Product A', category='Fresh', weight=2.5)
        response = self.client.post(reverse('index'), {'product': product.pk, 'order_quantity': 2})
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Order.objects.count(), 0)


@override_settings(PASSWORD_HASHERS=FAST_HASHERS)
class PageTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user('customer', 'customer@example.com', PASSWORD)
        self.client.login(username='customer', password=PASSWORD)

    def test_pages_render_for_logged_in_user(self):
        for name in PROTECTED_URL_NAMES:
            if name in ('products', 'customers_index'):
                continue
            with self.subTest(url=name):
                response = self.client.get(reverse(name))
                self.assertEqual(response.status_code, 200)

    def test_customers_index_redirects_to_index(self):
        response = self.client.get(reverse('customers_index'))
        self.assertRedirects(response, reverse('index'))

    def test_base_template_renders_for_anonymous_user(self):
        html = render_to_string('base.html', {'user': AnonymousUser()})
        self.assertIn(reverse('user-login'), html)
        self.assertIn(reverse('user-register'), html)


@override_settings(PASSWORD_HASHERS=FAST_HASHERS)
class OrderFlowTests(TestCase):
    def setUp(self):
        self.staff = User.objects.create_superuser('manager', 'manager@example.com', PASSWORD)
        self.customer = User.objects.create_user('customer', 'customer@example.com', PASSWORD)
        self.other = User.objects.create_user('other', 'other@example.com', PASSWORD)

    def test_happy_path_from_product_to_order(self):
        # Staff add a product to the catalogue.
        self.client.login(username='manager', password=PASSWORD)
        response = self.client.post(
            reverse('products'), {'name': 'Product A', 'category': 'Fresh', 'weight': 2.5})
        self.assertRedirects(response, reverse('products'))
        product = Product.objects.get(name='Product A')
        response = self.client.get(reverse('products'))
        self.assertContains(response, 'Product A')
        self.client.logout()

        # The customer logs in and lands on the order page.
        response = self.client.post(
            reverse('user-login'), {'username': 'customer', 'password': PASSWORD})
        self.assertRedirects(response, reverse('index'))
        response = self.client.get(reverse('index'))
        self.assertContains(response, 'Order Stock')
        self.assertContains(response, 'Product A')

        # The customer places an order and sees it in the order records.
        response = self.client.post(
            reverse('index'), {'product': product.pk, 'order_quantity': 12})
        self.assertRedirects(response, reverse('index'))
        order = Order.objects.get()
        self.assertEqual(order.customer, self.customer)
        self.assertEqual(order.product, product)
        self.assertEqual(order.order_quantity, 12)
        response = self.client.get(reverse('index'))
        self.assertEqual(list(response.context['orders']), [order])
        self.assertContains(response, '<td>12</td>', html=True)
        self.client.logout()

        # Staff see the order on the orders page.
        self.client.login(username='manager', password=PASSWORD)
        response = self.client.get(reverse('orders'))
        self.assertEqual(list(response.context['order_list']), [order])
        self.assertContains(response, 'customer')

    def test_invalid_order_is_rejected(self):
        product = Product.objects.create(name='Product A', category='Fresh', weight=2.5)
        self.client.login(username='customer', password=PASSWORD)
        response = self.client.post(
            reverse('index'), {'product': product.pk, 'order_quantity': 0})
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.context['form'].errors)
        self.assertEqual(Order.objects.count(), 0)

    def test_customers_only_see_their_own_orders(self):
        product = Product.objects.create(name='Product A', category='Fresh', weight=2.5)
        mine = Order.objects.create(product=product, customer=self.customer, order_quantity=1)
        Order.objects.create(product=product, customer=self.other, order_quantity=7)
        self.client.login(username='customer', password=PASSWORD)
        response = self.client.get(reverse('index'))
        self.assertEqual(list(response.context['orders']), [mine])
        response = self.client.get(reverse('orders'))
        self.assertEqual(list(response.context['order_list']), [mine])

    def test_staff_dashboard_is_shown_to_superusers(self):
        self.client.login(username='manager', password=PASSWORD)
        response = self.client.get(reverse('index'))
        self.assertContains(response, 'Dashboard')
        self.assertNotContains(response, 'Order Stock')

    def test_customers_cannot_manage_products(self):
        self.client.login(username='customer', password=PASSWORD)
        response = self.client.get(reverse('products'))
        self.assertRedirects(response, reverse('index'))
        response = self.client.post(
            reverse('products'), {'name': 'Product B', 'category': 'Fresh', 'weight': 1})
        self.assertRedirects(response, reverse('index'))
        self.assertEqual(Product.objects.count(), 0)


class RouterTests(SimpleTestCase):
    def setUp(self):
        self.auth_router = AuthRouter()
        self.odms_router = sageodmsRouter()

    def test_auth_apps_always_use_default(self):
        self.assertEqual(self.auth_router.db_for_read(User), 'default')
        self.assertEqual(self.auth_router.db_for_write(User), 'default')
        self.assertTrue(self.auth_router.allow_migrate('default', 'auth'))
        self.assertTrue(self.auth_router.allow_migrate('default', 'user'))
        self.assertFalse(self.auth_router.allow_migrate('sageodms', 'auth'))
        self.assertIsNone(self.auth_router.db_for_read(Product))
        self.assertIsNone(self.auth_router.allow_migrate('default', 'odms'))

    @override_settings(SAGEODMS_ENABLED=False)
    def test_sqlite_only_mode_keeps_everything_on_default(self):
        self.assertEqual(self.odms_router.db_for_read(Product), 'default')
        self.assertEqual(self.odms_router.db_for_write(Order), 'default')
        self.assertEqual(self.odms_router.db_for_read(Stkitem), 'default')
        self.assertEqual(self.odms_router.db_for_write(Stkitem), 'default')
        self.assertTrue(self.odms_router.allow_migrate('default', 'odms'))
        self.assertIsNone(self.odms_router.db_for_read(User))

    @override_settings(SAGEODMS_ENABLED=True)
    def test_erp_mode_routes_erp_tables_to_sageodms(self):
        self.assertEqual(self.odms_router.db_for_read(Stkitem), 'sageodms')
        self.assertEqual(self.odms_router.db_for_write(Whsestk), 'sageodms')
        self.assertEqual(self.odms_router.db_for_read(Product), 'default')
        self.assertEqual(self.odms_router.db_for_write(Order), 'default')
        self.assertTrue(self.odms_router.allow_migrate('default', 'odms'))
        self.assertFalse(self.odms_router.allow_migrate('sageodms', 'odms'))
        self.assertFalse(self.odms_router.allow_migrate('sageodms', 'auth'))
        self.assertFalse(self.odms_router.allow_migrate('sageodms', 'user'))
