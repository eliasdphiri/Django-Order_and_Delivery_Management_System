from django.contrib.auth.models import User
from django.test import TestCase, override_settings
from django.urls import reverse

from .forms import CreateUserForm
from .models import Profile

PASSWORD = 'odms-test-pass-123'

# A fast hasher keeps the suite quick. It is only used by the tests.
FAST_HASHERS = ['django.contrib.auth.hashers.MD5PasswordHasher']


@override_settings(PASSWORD_HASHERS=FAST_HASHERS)
class ProfileModelTests(TestCase):
    def test_profile_is_created_with_user(self):
        user = User.objects.create_user('customer', 'customer@example.com', PASSWORD)
        profile = Profile.objects.get(customer=user)
        self.assertEqual(user.profile, profile)
        self.assertEqual(str(profile), 'customer-Profile')
        self.assertEqual(profile.image.name, 'default.png')

    def test_saving_user_again_keeps_a_single_profile(self):
        user = User.objects.create_user('customer', 'customer@example.com', PASSWORD)
        user.email = 'new@example.com'
        user.save()
        self.assertEqual(Profile.objects.filter(customer=user).count(), 1)

    def test_user_without_profile_gets_one_on_save(self):
        user = User.objects.create_user('customer', 'customer@example.com', PASSWORD)
        Profile.objects.filter(customer=user).delete()
        user = User.objects.get(pk=user.pk)
        user.save()
        self.assertTrue(Profile.objects.filter(customer=user).exists())


@override_settings(PASSWORD_HASHERS=FAST_HASHERS)
class RegisterTests(TestCase):
    def test_register_page_renders(self):
        response = self.client.get(reverse('user-register'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Register Here')

    def test_register_creates_user_and_profile(self):
        response = self.client.post(reverse('user-register'), {
            'username': 'newcustomer',
            'email': 'newcustomer@example.com',
            'password1': PASSWORD,
            'password2': PASSWORD,
        })
        self.assertRedirects(response, reverse('user-login'))
        user = User.objects.get(username='newcustomer')
        self.assertEqual(user.email, 'newcustomer@example.com')
        self.assertTrue(Profile.objects.filter(customer=user).exists())

    def test_register_form_rejects_bad_input(self):
        form = CreateUserForm({
            'username': 'newcustomer',
            'email': 'not-an-email',
            'password1': PASSWORD,
            'password2': 'different-pass-456',
        })
        self.assertFalse(form.is_valid())
        self.assertIn('email', form.errors)
        self.assertIn('password2', form.errors)

    def test_invalid_registration_does_not_create_user(self):
        response = self.client.post(reverse('user-register'), {
            'username': 'newcustomer',
            'email': 'newcustomer@example.com',
            'password1': PASSWORD,
            'password2': 'different-pass-456',
        })
        self.assertEqual(response.status_code, 200)
        self.assertFalse(User.objects.filter(username='newcustomer').exists())


@override_settings(PASSWORD_HASHERS=FAST_HASHERS)
class LoginLogoutTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user('customer', 'customer@example.com', PASSWORD)

    def test_landing_page_is_the_login_page(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Login Page')

    def test_login_redirects_to_index(self):
        response = self.client.post(
            reverse('user-login'), {'username': 'customer', 'password': PASSWORD})
        self.assertRedirects(response, reverse('index'))

    def test_wrong_password_is_rejected(self):
        response = self.client.post(
            reverse('user-login'), {'username': 'customer', 'password': 'wrong-pass'})
        self.assertEqual(response.status_code, 200)
        self.assertNotIn('_auth_user_id', self.client.session)

    def test_logout_requires_post_and_signs_out(self):
        self.client.login(username='customer', password=PASSWORD)
        self.assertEqual(self.client.get(reverse('user-logout')).status_code, 405)
        response = self.client.post(reverse('user-logout'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'You have signed out')
        self.assertNotIn('_auth_user_id', self.client.session)


@override_settings(PASSWORD_HASHERS=FAST_HASHERS)
class ProfileViewTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user('customer', 'customer@example.com', PASSWORD)

    def test_profile_pages_require_login(self):
        login_url = reverse('user-login')
        for name in ('user-profile', 'user-profile-update'):
            with self.subTest(url=name):
                url = reverse(name)
                response = self.client.get(url)
                self.assertRedirects(response, f'{login_url}?next={url}')

    def test_profile_page_renders(self):
        self.client.login(username='customer', password=PASSWORD)
        response = self.client.get(reverse('user-profile'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'customer@example.com')
        self.assertContains(response, '/media/default.png')

    def test_profile_update(self):
        self.client.login(username='customer', password=PASSWORD)
        response = self.client.get(reverse('user-profile-update'))
        self.assertEqual(response.status_code, 200)
        response = self.client.post(reverse('user-profile-update'), {
            'username': 'customer',
            'email': 'updated@example.com',
            'phone': '0123456789',
            'address': '1 Example Street',
        })
        self.assertRedirects(response, reverse('user-profile'))
        self.user.refresh_from_db()
        self.assertEqual(self.user.email, 'updated@example.com')
        self.assertEqual(self.user.profile.phone, '0123456789')
        self.assertEqual(self.user.profile.address, '1 Example Street')
