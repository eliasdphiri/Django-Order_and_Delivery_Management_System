from django.db import models
from django.contrib.auth.models import User


# ---------------------------------------------------------------------------
# ODMS models. Managed by Django migrations and stored in the local database.
# ---------------------------------------------------------------------------

CATEGORY = (
    ('Fresh', 'Fresh'),
    ('Frozen', 'Frozen'),
    ('Processed', 'Processed'),
    ('Packaging', 'Packaging'),
)

CHANNEL = (
    ('Traditional', 'Traditional'),
    ('Modern Trade', 'Modern Trade'),
    ('Horeca', 'Horeca'),
    ('Export', 'Export'),
    ('Company Store', 'Company Store'),
)

ROUTE = (
    ('North', 'North'),
    ('South East', 'South East'),
    ('Central', 'Central'),
    ('West', 'West'),
)

PRIORITY = (
    ('P1', 'P1'),
    ('P2', 'P2'),
    ('P3', 'P3'),
)


class Product(models.Model):
    name = models.CharField(max_length=100, null=True)
    category = models.CharField(max_length=100, choices=CATEGORY, null=True)
    weight = models.FloatField(null=True)

    class Meta:
        verbose_name_plural = 'Products'

    def __str__(self):
        return f'{self.name}-{self.category}'


class Order(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, null=True)
    customer = models.ForeignKey(User, on_delete=models.CASCADE, null=True)
    order_quantity = models.PositiveIntegerField(null=True)
    channel = models.CharField(max_length=200, choices=CHANNEL, null=True, blank=True)
    route = models.CharField(max_length=200, choices=ROUTE, null=True, blank=True)
    priority = models.CharField(max_length=10, choices=PRIORITY, null=True, blank=True)
    date = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = 'Customer Orders'

    def __str__(self):
        return f'{self.product} ordered by {self.customer}'


# ---------------------------------------------------------------------------
# External ERP tables (SQL Server). Introspected with `manage.py inspectdb`.
#
# These models are unmanaged: Django never creates, alters or drops the
# tables. They are routed to the 'sageodms' database when it is configured
# (see routers/db_routers.py) and are not queried when the project runs on
# SQLite alone.
# Feel free to rename the models, but don't rename db_table values or field names.
# ---------------------------------------------------------------------------


class Salesrep(models.Model):
    idsalesrep = models.AutoField(db_column='idSalesRep', primary_key=True)  # Field name made lowercase.
    code = models.CharField(db_column='Code', max_length=20)  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=30, blank=True, null=True)  # Field name made lowercase.
    method = models.SmallIntegerField(db_column='Method', blank=True, null=True)  # Field name made lowercase.
    target1 = models.FloatField(db_column='Target1', blank=True, null=True)  # Field name made lowercase.
    commission1 = models.FloatField(db_column='Commission1', blank=True, null=True)  # Field name made lowercase.
    target2 = models.FloatField(db_column='Target2', blank=True, null=True)  # Field name made lowercase.
    commission2 = models.FloatField(db_column='Commission2', blank=True, null=True)  # Field name made lowercase.
    target3 = models.FloatField(db_column='Target3', blank=True, null=True)  # Field name made lowercase.
    commission3 = models.FloatField(db_column='Commission3', blank=True, null=True)  # Field name made lowercase.
    target4 = models.FloatField(db_column='Target4', blank=True, null=True)  # Field name made lowercase.
    commission4 = models.FloatField(db_column='Commission4', blank=True, null=True)  # Field name made lowercase.
    target5 = models.FloatField(db_column='Target5', blank=True, null=True)  # Field name made lowercase.
    commission5 = models.FloatField(db_column='Commission5', blank=True, null=True)  # Field name made lowercase.
    address1 = models.CharField(db_column='Address1', max_length=40, blank=True, null=True)  # Field name made lowercase.
    address2 = models.CharField(db_column='Address2', max_length=40, blank=True, null=True)  # Field name made lowercase.
    address3 = models.CharField(db_column='Address3', max_length=40, blank=True, null=True)  # Field name made lowercase.
    entity = models.CharField(db_column='Entity', max_length=40, blank=True, null=True)  # Field name made lowercase.
    rep_on_hold = models.CharField(db_column='Rep_On_Hold', max_length=1, blank=True, null=True)  # Field name made lowercase.
    bank_account = models.CharField(db_column='Bank_Account', max_length=40, blank=True, null=True)  # Field name made lowercase.
    comment1 = models.CharField(db_column='Comment1', max_length=80, blank=True, null=True)  # Field name made lowercase.
    comment2 = models.CharField(db_column='Comment2', max_length=80, blank=True, null=True)  # Field name made lowercase.
    salesrep_ibranchid = models.IntegerField(db_column='SalesRep_iBranchID', blank=True, null=True)  # Field name made lowercase.
    salesrep_dcreateddate = models.DateTimeField(db_column='SalesRep_dCreatedDate', blank=True, null=True)  # Field name made lowercase.
    salesrep_dmodifieddate = models.DateTimeField(db_column='SalesRep_dModifiedDate', blank=True, null=True)  # Field name made lowercase.
    salesrep_icreatedbranchid = models.IntegerField(db_column='SalesRep_iCreatedBranchID', blank=True, null=True)  # Field name made lowercase.
    salesrep_imodifiedbranchid = models.IntegerField(db_column='SalesRep_iModifiedBranchID', blank=True, null=True)  # Field name made lowercase.
    salesrep_icreatedagentid = models.IntegerField(db_column='SalesRep_iCreatedAgentID', blank=True, null=True)  # Field name made lowercase.
    salesrep_imodifiedagentid = models.IntegerField(db_column='SalesRep_iModifiedAgentID', blank=True, null=True)  # Field name made lowercase.
    salesrep_ichangesetid = models.IntegerField(db_column='SalesRep_iChangeSetID', blank=True, null=True)  # Field name made lowercase.
    salesrep_checksum = models.TextField(db_column='SalesRep_Checksum', blank=True, null=True)  # Field name made lowercase. This field type is a guess.

    class Meta:
        managed = False
        db_table = 'SalesRep'


class Stkitem(models.Model):
    stocklink = models.AutoField(db_column='StockLink', primary_key=True)  # Field name made lowercase.
    code = models.CharField(db_column='Code', max_length=400, blank=True, null=True)  # Field name made lowercase.
    description_1 = models.CharField(db_column='Description_1', max_length=50, blank=True, null=True)  # Field name made lowercase.
    description_2 = models.CharField(db_column='Description_2', max_length=50, blank=True, null=True)  # Field name made lowercase.
    description_3 = models.CharField(db_column='Description_3', max_length=50, blank=True, null=True)  # Field name made lowercase.
    serviceitem = models.BooleanField(db_column='ServiceItem')  # Field name made lowercase.
    itemactive = models.BooleanField(db_column='ItemActive')  # Field name made lowercase.
    whseitem = models.BooleanField(db_column='WhseItem')  # Field name made lowercase.
    serialitem = models.BooleanField(db_column='SerialItem')  # Field name made lowercase.
    duplicatesn = models.BooleanField(db_column='DuplicateSN')  # Field name made lowercase.
    strictsn = models.BooleanField(db_column='StrictSN')  # Field name made lowercase.
    bomcode = models.CharField(db_column='BomCode', max_length=1, blank=True, null=True)  # Field name made lowercase.
    smtrxcol = models.IntegerField(db_column='SMtrxCol', blank=True, null=True)  # Field name made lowercase.
    pmtrxcol = models.IntegerField(db_column='PMtrxCol', blank=True, null=True)  # Field name made lowercase.
    cmodel = models.CharField(db_column='cModel', max_length=50, blank=True, null=True)  # Field name made lowercase.
    crevision = models.CharField(db_column='cRevision', max_length=50, blank=True, null=True)  # Field name made lowercase.
    ccomponent = models.CharField(db_column='cComponent', max_length=50, blank=True, null=True)  # Field name made lowercase.
    ddatereleased = models.DateTimeField(db_column='dDateReleased', blank=True, null=True)  # Field name made lowercase.
    dstkitemtimestamp = models.DateTimeField(db_column='dStkitemTimeStamp', blank=True, null=True)  # Field name made lowercase.
    iinvsegvalue1id = models.IntegerField(db_column='iInvSegValue1ID', blank=True, null=True)  # Field name made lowercase.
    iinvsegvalue2id = models.IntegerField(db_column='iInvSegValue2ID', blank=True, null=True)  # Field name made lowercase.
    iinvsegvalue3id = models.IntegerField(db_column='iInvSegValue3ID', blank=True, null=True)  # Field name made lowercase.
    iinvsegvalue4id = models.IntegerField(db_column='iInvSegValue4ID', blank=True, null=True)  # Field name made lowercase.
    iinvsegvalue5id = models.IntegerField(db_column='iInvSegValue5ID', blank=True, null=True)  # Field name made lowercase.
    iinvsegvalue6id = models.IntegerField(db_column='iInvSegValue6ID', blank=True, null=True)  # Field name made lowercase.
    iinvsegvalue7id = models.IntegerField(db_column='iInvSegValue7ID', blank=True, null=True)  # Field name made lowercase.
    cextdescription = models.CharField(db_column='cExtDescription', max_length=255, blank=True, null=True)  # Field name made lowercase.
    csimplecode = models.CharField(db_column='cSimpleCode', max_length=20, blank=True, null=True)  # Field name made lowercase.
    bcommissionitem = models.BooleanField(db_column='bCommissionItem')  # Field name made lowercase.
    blotitem = models.BooleanField(db_column='bLotItem')  # Field name made lowercase.
    ilotstatus = models.IntegerField(db_column='iLotStatus', blank=True, null=True)  # Field name made lowercase.
    blotmustexpire = models.BooleanField(db_column='bLotMustExpire')  # Field name made lowercase.
    iitemcostingmethod = models.IntegerField(db_column='iItemCostingMethod')  # Field name made lowercase.
    ieucommodityid = models.IntegerField(db_column='iEUCommodityID')  # Field name made lowercase.
    ieusupplementaryunitid = models.IntegerField(db_column='iEUSupplementaryUnitID')  # Field name made lowercase.
    fnetmass = models.FloatField(db_column='fNetMass')  # Field name made lowercase.
    iuomstockingunitid = models.IntegerField(db_column='iUOMStockingUnitID', blank=True, null=True)  # Field name made lowercase.
    iuomdefpurchaseunitid = models.IntegerField(db_column='iUOMDefPurchaseUnitID', blank=True, null=True)  # Field name made lowercase.
    iuomdefsellunitid = models.IntegerField(db_column='iUOMDefSellUnitID', blank=True, null=True)  # Field name made lowercase.
    fstockgppercent = models.FloatField(db_column='fStockGPPercent', blank=True, null=True)  # Field name made lowercase.
    ceachdescription = models.CharField(db_column='cEachDescription', max_length=30, blank=True, null=True)  # Field name made lowercase.
    cmeasurement = models.CharField(db_column='cMeasurement', max_length=5, blank=True, null=True)  # Field name made lowercase.
    fbuylength = models.FloatField(db_column='fBuyLength', blank=True, null=True)  # Field name made lowercase.
    fbuywidth = models.FloatField(db_column='fBuyWidth', blank=True, null=True)  # Field name made lowercase.
    fbuyheight = models.FloatField(db_column='fBuyHeight', blank=True, null=True)  # Field name made lowercase.
    fbuyarea = models.FloatField(db_column='fBuyArea', blank=True, null=True)  # Field name made lowercase.
    fbuyvolume = models.FloatField(db_column='fBuyVolume', blank=True, null=True)  # Field name made lowercase.
    cbuyweight = models.FloatField(db_column='cBuyWeight', blank=True, null=True)  # Field name made lowercase.
    cbuyunit = models.CharField(db_column='cBuyUnit', max_length=5, blank=True, null=True)  # Field name made lowercase.
    fselllength = models.FloatField(db_column='fSellLength', blank=True, null=True)  # Field name made lowercase.
    fsellwidth = models.FloatField(db_column='fSellWidth', blank=True, null=True)  # Field name made lowercase.
    fsellheight = models.FloatField(db_column='fSellHeight', blank=True, null=True)  # Field name made lowercase.
    fsellarea = models.FloatField(db_column='fSellArea', blank=True, null=True)  # Field name made lowercase.
    fsellvolume = models.FloatField(db_column='fSellVolume', blank=True, null=True)  # Field name made lowercase.
    csellweight = models.FloatField(db_column='cSellWeight', blank=True, null=True)  # Field name made lowercase.
    csellunit = models.CharField(db_column='cSellUnit', max_length=5, blank=True, null=True)  # Field name made lowercase.
    boverridesell = models.BooleanField(db_column='bOverrideSell', blank=True, null=True)  # Field name made lowercase.
    buomitem = models.BooleanField(db_column='bUOMItem')  # Field name made lowercase.
    bdimensionitem = models.BooleanField(db_column='bDimensionItem')  # Field name made lowercase.
    bvasitem = models.BooleanField(db_column='bVASItem')  # Field name made lowercase.
    bairtimeitem = models.BooleanField(db_column='bAirtimeItem')  # Field name made lowercase.
    iattributegroupid = models.IntegerField(db_column='iAttributeGroupID')  # Field name made lowercase.
    xattribute = models.TextField(db_column='xAttribute', blank=True, null=True)  # Field name made lowercase. This field type is a guess.
    stkitem_ibranchid = models.IntegerField(db_column='StkItem_iBranchID', blank=True, null=True)  # Field name made lowercase.
    stkitem_dcreateddate = models.DateTimeField(db_column='StkItem_dCreatedDate', blank=True, null=True)  # Field name made lowercase.
    stkitem_dmodifieddate = models.DateTimeField(db_column='StkItem_dModifiedDate', blank=True, null=True)  # Field name made lowercase.
    stkitem_icreatedbranchid = models.IntegerField(db_column='StkItem_iCreatedBranchID', blank=True, null=True)  # Field name made lowercase.
    stkitem_imodifiedbranchid = models.IntegerField(db_column='StkItem_iModifiedBranchID', blank=True, null=True)  # Field name made lowercase.
    stkitem_icreatedagentid = models.IntegerField(db_column='StkItem_iCreatedAgentID', blank=True, null=True)  # Field name made lowercase.
    stkitem_imodifiedagentid = models.IntegerField(db_column='StkItem_iModifiedAgentID', blank=True, null=True)  # Field name made lowercase.
    stkitem_ichangesetid = models.IntegerField(db_column='StkItem_iChangeSetID', blank=True, null=True)  # Field name made lowercase.
    stkitem_checksum = models.TextField(db_column='StkItem_Checksum', blank=True, null=True)  # Field name made lowercase. This field type is a guess.
    bsynctosot = models.BooleanField(db_column='bSyncToSOT')  # Field name made lowercase.
    imajorindustrycodeid = models.IntegerField(db_column='iMajorIndustryCodeID', blank=True, null=True)  # Field name made lowercase.
    bimportedservices = models.BooleanField(db_column='bImportedServices')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'StkItem'


class Tills(models.Model):
    idtills = models.AutoField(db_column='IdTills', primary_key=True)  # Field name made lowercase.
    tillno = models.CharField(db_column='TillNo', max_length=4)  # Field name made lowercase.
    iwarehouseid = models.IntegerField(db_column='iWarehouseID', blank=True, null=True)  # Field name made lowercase.
    ideviceiddisplay = models.IntegerField(db_column='iDeviceIDDisplay', blank=True, null=True)  # Field name made lowercase.
    ideviceiddrawer = models.IntegerField(db_column='iDeviceIDDrawer', blank=True, null=True)  # Field name made lowercase.
    ideviceidprinter = models.IntegerField(db_column='iDeviceIDPrinter', blank=True, null=True)  # Field name made lowercase.
    ideviceidfiscalprinter = models.IntegerField(db_column='iDeviceIDFiscalPrinter', blank=True, null=True)  # Field name made lowercase.
    ideviceidpinpad = models.IntegerField(db_column='iDeviceIDPinPad', blank=True, null=True)  # Field name made lowercase.
    cterminalid = models.CharField(db_column='cTerminalID', max_length=20, blank=True, null=True)  # Field name made lowercase.
    tills_ibranchid = models.IntegerField(db_column='Tills_iBranchID', blank=True, null=True)  # Field name made lowercase.
    tills_dcreateddate = models.DateTimeField(db_column='Tills_dCreatedDate', blank=True, null=True)  # Field name made lowercase.
    tills_dmodifieddate = models.DateTimeField(db_column='Tills_dModifiedDate', blank=True, null=True)  # Field name made lowercase.
    tills_icreatedbranchid = models.IntegerField(db_column='Tills_iCreatedBranchID', blank=True, null=True)  # Field name made lowercase.
    tills_imodifiedbranchid = models.IntegerField(db_column='Tills_iModifiedBranchID', blank=True, null=True)  # Field name made lowercase.
    tills_icreatedagentid = models.IntegerField(db_column='Tills_iCreatedAgentID', blank=True, null=True)  # Field name made lowercase.
    tills_imodifiedagentid = models.IntegerField(db_column='Tills_iModifiedAgentID', blank=True, null=True)  # Field name made lowercase.
    tills_ichangesetid = models.IntegerField(db_column='Tills_iChangeSetID', blank=True, null=True)  # Field name made lowercase.
    tills_checksum = models.TextField(db_column='Tills_Checksum', blank=True, null=True)  # Field name made lowercase. This field type is a guess.

    class Meta:
        managed = False
        db_table = 'Tills'


class Whsemst(models.Model):
    whselink = models.AutoField(db_column='WhseLink', primary_key=True)  # Field name made lowercase.
    code = models.CharField(db_column='Code', max_length=20)  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=50)  # Field name made lowercase.
    knownas = models.CharField(db_column='KnownAs', max_length=50, blank=True, null=True)  # Field name made lowercase.
    address1 = models.CharField(db_column='Address1', max_length=40, blank=True, null=True)  # Field name made lowercase.
    address2 = models.CharField(db_column='Address2', max_length=40, blank=True, null=True)  # Field name made lowercase.
    address3 = models.CharField(db_column='Address3', max_length=40, blank=True, null=True)  # Field name made lowercase.
    postcode = models.CharField(db_column='PostCode', max_length=15, blank=True, null=True)  # Field name made lowercase.
    tel = models.CharField(db_column='Tel', max_length=15, blank=True, null=True)  # Field name made lowercase.
    manager = models.CharField(db_column='Manager', max_length=30, blank=True, null=True)  # Field name made lowercase.
    banklink = models.IntegerField(db_column='BankLink', blank=True, null=True)  # Field name made lowercase.
    branchcode = models.CharField(db_column='BranchCode', max_length=30, blank=True, null=True)  # Field name made lowercase.
    bankaccnum = models.CharField(db_column='BankAccNum', max_length=30, blank=True, null=True)  # Field name made lowercase.
    bankacctype = models.CharField(db_column='BankAccType', max_length=30, blank=True, null=True)  # Field name made lowercase.
    email = models.CharField(db_column='EMail', max_length=60, blank=True, null=True)  # Field name made lowercase.
    modemtel = models.CharField(db_column='ModemTel', max_length=15, blank=True, null=True)  # Field name made lowercase.
    defaultwhse = models.BooleanField(db_column='DefaultWhse')  # Field name made lowercase.
    addnewstock = models.BooleanField(db_column='AddNewStock')  # Field name made lowercase.
    dwarehousetimestamp = models.DateTimeField(db_column='dWarehouseTimeStamp', blank=True, null=True)  # Field name made lowercase.
    iwhsetypeid = models.IntegerField(db_column='iWhseTypeID')  # Field name made lowercase.
    ballowtobuyinto = models.BooleanField(db_column='bAllowToBuyInto')  # Field name made lowercase.
    ballowtosellfrom = models.BooleanField(db_column='bAllowToSellFrom')  # Field name made lowercase.
    ballownegstock = models.BooleanField(db_column='bAllowNegStock')  # Field name made lowercase.
    idefaultitemgroupid = models.IntegerField(db_column='iDefaultItemGroupID', blank=True, null=True)  # Field name made lowercase.
    ballowmultibinlocations = models.BooleanField(db_column='bAllowMultiBinLocations')  # Field name made lowercase.
    whsemst_ibranchid = models.IntegerField(db_column='WhseMst_iBranchID', blank=True, null=True)  # Field name made lowercase.
    whsemst_dcreateddate = models.DateTimeField(db_column='WhseMst_dCreatedDate', blank=True, null=True)  # Field name made lowercase.
    whsemst_dmodifieddate = models.DateTimeField(db_column='WhseMst_dModifiedDate', blank=True, null=True)  # Field name made lowercase.
    whsemst_icreatedbranchid = models.IntegerField(db_column='WhseMst_iCreatedBranchID', blank=True, null=True)  # Field name made lowercase.
    whsemst_imodifiedbranchid = models.IntegerField(db_column='WhseMst_iModifiedBranchID', blank=True, null=True)  # Field name made lowercase.
    whsemst_icreatedagentid = models.IntegerField(db_column='WhseMst_iCreatedAgentID', blank=True, null=True)  # Field name made lowercase.
    whsemst_imodifiedagentid = models.IntegerField(db_column='WhseMst_iModifiedAgentID', blank=True, null=True)  # Field name made lowercase.
    whsemst_ichangesetid = models.IntegerField(db_column='WhseMst_iChangeSetID', blank=True, null=True)  # Field name made lowercase.
    whsemst_checksum = models.TextField(db_column='WhseMst_Checksum', blank=True, null=True)  # Field name made lowercase. This field type is a guess.
    busedefaultbinlevels = models.BooleanField(db_column='bUseDefaultBinLevels')  # Field name made lowercase.
    idefaultwhsesalesbinid = models.IntegerField(db_column='iDefaultWhseSalesBinID', blank=True, null=True)  # Field name made lowercase.
    idefaultwhsepurchasebinid = models.IntegerField(db_column='iDefaultWhsePurchaseBinID', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'WhseMst'


class Whsestk(models.Model):
    idwhsestk = models.BigAutoField(db_column='IdWhseStk', primary_key=True)  # Field name made lowercase.
    whwhseid = models.IntegerField(db_column='WHWhseID', blank=True, null=True)  # Field name made lowercase.
    whstocklink = models.IntegerField(db_column='WHStockLink')  # Field name made lowercase.
    whstockgroup = models.CharField(db_column='WHStockGroup', max_length=20, blank=True, null=True)  # Field name made lowercase.
    whqtyonhand = models.FloatField(db_column='WHQtyOnHand')  # Field name made lowercase.
    whqtyonso = models.FloatField(db_column='WHQtyOnSO')  # Field name made lowercase.
    whqtyonpo = models.FloatField(db_column='WHQtyOnPO')  # Field name made lowercase.
    whqtyreserved = models.FloatField(db_column='WHQtyReserved')  # Field name made lowercase.
    whttinv = models.CharField(db_column='WHTTInv', max_length=10, blank=True, null=True)  # Field name made lowercase.
    whttcrn = models.CharField(db_column='WHTTCrn', max_length=10, blank=True, null=True)  # Field name made lowercase.
    whttgrv = models.CharField(db_column='WHTTGrv', max_length=10, blank=True, null=True)  # Field name made lowercase.
    whttrts = models.CharField(db_column='WHTTRts', max_length=10, blank=True, null=True)  # Field name made lowercase.
    whbarcode = models.CharField(db_column='WHBarCode', max_length=400, blank=True, null=True)  # Field name made lowercase.
    whre_ord_lvl = models.FloatField(db_column='WHRe_Ord_Lvl', blank=True, null=True)  # Field name made lowercase.
    whre_ord_qty = models.FloatField(db_column='WHRe_Ord_Qty', blank=True, null=True)  # Field name made lowercase.
    whmin_lvl = models.FloatField(db_column='WHMin_Lvl', blank=True, null=True)  # Field name made lowercase.
    whmax_lvl = models.FloatField(db_column='WHMax_Lvl', blank=True, null=True)  # Field name made lowercase.
    whusepricedefs = models.BooleanField(db_column='WHUsePriceDefs')  # Field name made lowercase.
    whuseinfodefs = models.BooleanField(db_column='WHUseInfoDefs')  # Field name made lowercase.
    whuseorderdefs = models.BooleanField(db_column='WHUseOrderDefs')  # Field name made lowercase.
    whusedefaultdefs = models.BooleanField(db_column='WHUseDefaultDefs')  # Field name made lowercase.
    whpackcode = models.CharField(db_column='WHPackCode', max_length=5, blank=True, null=True)  # Field name made lowercase.
    whjobqty = models.FloatField(db_column='WHJobQty')  # Field name made lowercase.
    ibinlocationid = models.IntegerField(db_column='iBinLocationID', blank=True, null=True)  # Field name made lowercase.
    flgrvcount = models.FloatField(db_column='fLGRVCount', blank=True, null=True)  # Field name made lowercase.
    whmfpqty = models.FloatField(db_column='WHMFPQty')  # Field name made lowercase.
    whusesupplierdefs = models.BooleanField(db_column='WHUseSupplierDefs')  # Field name made lowercase.
    faveragecost = models.FloatField(db_column='fAverageCost')  # Field name made lowercase.
    flatestcost = models.FloatField(db_column='fLatestCost')  # Field name made lowercase.
    flowestcost = models.FloatField(db_column='fLowestCost')  # Field name made lowercase.
    fhighestcost = models.FloatField(db_column='fHighestCost')  # Field name made lowercase.
    fmanualcost = models.FloatField(db_column='fManualCost')  # Field name made lowercase.
    fwhselastgrvcost = models.FloatField(db_column='fWhseLastGRVCost')  # Field name made lowercase.
    bwhallownegstock = models.BooleanField(db_column='bWHAllowNegStock')  # Field name made lowercase.
    fwhqtytodeliver = models.FloatField(db_column='fWHQtyToDeliver', blank=True, null=True)  # Field name made lowercase.
    whsestk_fleaddays = models.FloatField(db_column='WhseStk_fLeadDays', blank=True, null=True)  # Field name made lowercase.
    whbuyingagentid = models.IntegerField(db_column='WHBuyingAgentID', blank=True, null=True)  # Field name made lowercase.
    fibtqtytoissue = models.FloatField(db_column='fIBTQtyToIssue')  # Field name made lowercase.
    fibtqtytoreceive = models.FloatField(db_column='fIBTQtyToReceive')  # Field name made lowercase.
    whsestk_ibranchid = models.IntegerField(db_column='WhseStk_iBranchID', blank=True, null=True)  # Field name made lowercase.
    whsestk_dcreateddate = models.DateTimeField(db_column='WhseStk_dCreatedDate', blank=True, null=True)  # Field name made lowercase.
    whsestk_dmodifieddate = models.DateTimeField(db_column='WhseStk_dModifiedDate', blank=True, null=True)  # Field name made lowercase.
    whsestk_icreatedbranchid = models.IntegerField(db_column='WhseStk_iCreatedBranchID', blank=True, null=True)  # Field name made lowercase.
    whsestk_imodifiedbranchid = models.IntegerField(db_column='WhseStk_iModifiedBranchID', blank=True, null=True)  # Field name made lowercase.
    whsestk_icreatedagentid = models.IntegerField(db_column='WhseStk_iCreatedAgentID', blank=True, null=True)  # Field name made lowercase.
    whsestk_imodifiedagentid = models.IntegerField(db_column='WhseStk_iModifiedAgentID', blank=True, null=True)  # Field name made lowercase.
    whsestk_ichangesetid = models.IntegerField(db_column='WhseStk_iChangeSetID', blank=True, null=True)  # Field name made lowercase.
    whsestk_checksum = models.TextField(db_column='WhseStk_Checksum', blank=True, null=True)  # Field name made lowercase. This field type is a guess.

    class Meta:
        managed = False
        db_table = 'WhseStk'


class Etblwhsetransferbatchlines(models.Model):
    idwhsetransferbatchlines = models.AutoField(db_column='idWhseTransferBatchLines', primary_key=True)  # Field name made lowercase.
    iwhsetransferbatchid = models.IntegerField(db_column='iWhseTransferBatchID', blank=True, null=True)  # Field name made lowercase.
    istockid = models.IntegerField(db_column='iStockID', blank=True, null=True)  # Field name made lowercase.
    ifromwhseid = models.IntegerField(db_column='iFromWhseID', blank=True, null=True)  # Field name made lowercase.
    itowhseid = models.IntegerField(db_column='iToWhseID', blank=True, null=True)  # Field name made lowercase.
    fquantity = models.FloatField(db_column='fQuantity', blank=True, null=True)  # Field name made lowercase.
    fcost = models.FloatField(db_column='fCost', blank=True, null=True)  # Field name made lowercase.
    creference = models.CharField(db_column='cReference', max_length=20, blank=True, null=True)  # Field name made lowercase.
    cdescription = models.CharField(db_column='cDescription', max_length=40, blank=True, null=True)  # Field name made lowercase.
    bisserialitem = models.BooleanField(db_column='bIsSerialItem')  # Field name made lowercase.
    iserialnumbergroupid = models.IntegerField(db_column='iSerialNumberGroupID', blank=True, null=True)  # Field name made lowercase.
    bislotitem = models.BooleanField(db_column='bIsLotItem')  # Field name made lowercase.
    ilotid = models.IntegerField(db_column='iLotID')  # Field name made lowercase.
    clotnumber = models.CharField(db_column='cLotNumber', max_length=50, blank=True, null=True)  # Field name made lowercase.
    dlotexpirydate = models.DateTimeField(db_column='dLotExpiryDate', blank=True, null=True)  # Field name made lowercase.
    iprojectid = models.IntegerField(db_column='iProjectID')  # Field name made lowercase.
    clinenotes = models.CharField(db_column='cLineNotes', max_length=1024, blank=True, null=True)  # Field name made lowercase.
    iunitsofmeasurestockingid = models.IntegerField(db_column='iUnitsOfMeasureStockingID', blank=True, null=True)  # Field name made lowercase.
    iunitsofmeasurecategoryid = models.IntegerField(db_column='iUnitsOfMeasureCategoryID', blank=True, null=True)  # Field name made lowercase.
    iunitsofmeasureid = models.IntegerField(db_column='iUnitsOfMeasureID', blank=True, null=True)  # Field name made lowercase.
    xwtattribute = models.TextField(db_column='xWTAttribute', blank=True, null=True)  # Field name made lowercase. This field type is a guess.
    field_etblwhsetransferbatchlines_ibranchid = models.IntegerField(db_column='_etblWhseTransferBatchLines_iBranchID', blank=True, null=True)  # Field name made lowercase. Field renamed because it started with '_'.
    field_etblwhsetransferbatchlines_dcreateddate = models.DateTimeField(db_column='_etblWhseTransferBatchLines_dCreatedDate', blank=True, null=True)  # Field name made lowercase. Field renamed because it started with '_'.
    field_etblwhsetransferbatchlines_dmodifieddate = models.DateTimeField(db_column='_etblWhseTransferBatchLines_dModifiedDate', blank=True, null=True)  # Field name made lowercase. Field renamed because it started with '_'.
    field_etblwhsetransferbatchlines_icreatedbranchid = models.IntegerField(db_column='_etblWhseTransferBatchLines_iCreatedBranchID', blank=True, null=True)  # Field name made lowercase. Field renamed because it started with '_'.
    field_etblwhsetransferbatchlines_imodifiedbranchid = models.IntegerField(db_column='_etblWhseTransferBatchLines_iModifiedBranchID', blank=True, null=True)  # Field name made lowercase. Field renamed because it started with '_'.
    field_etblwhsetransferbatchlines_icreatedagentid = models.IntegerField(db_column='_etblWhseTransferBatchLines_iCreatedAgentID', blank=True, null=True)  # Field name made lowercase. Field renamed because it started with '_'.
    field_etblwhsetransferbatchlines_imodifiedagentid = models.IntegerField(db_column='_etblWhseTransferBatchLines_iModifiedAgentID', blank=True, null=True)  # Field name made lowercase. Field renamed because it started with '_'.
    field_etblwhsetransferbatchlines_ichangesetid = models.IntegerField(db_column='_etblWhseTransferBatchLines_iChangeSetID', blank=True, null=True)  # Field name made lowercase. Field renamed because it started with '_'.
    field_etblwhsetransferbatchlines_checksum = models.TextField(db_column='_etblWhseTransferBatchLines_Checksum', blank=True, null=True)  # Field name made lowercase. Field renamed because it started with '_'. This field type is a guess.
    ifromstockbinlocationid = models.IntegerField(db_column='iFromStockBinLocationID')  # Field name made lowercase.
    itostockbinlocationid = models.IntegerField(db_column='iToStockBinLocationID')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = '_etblWhseTransferBatchLines'


class Etblwhsetransferbatches(models.Model):
    idwhsetransferbatch = models.AutoField(db_column='idWhseTransferBatch', primary_key=True)  # Field name made lowercase.
    cbatchno = models.CharField(db_column='cBatchNo', max_length=50, blank=True, null=True)  # Field name made lowercase.
    cbatchdescription = models.CharField(db_column='cBatchDescription', max_length=40, blank=True, null=True)  # Field name made lowercase.
    itrcodeid = models.IntegerField(db_column='iTrCodeID', blank=True, null=True)  # Field name made lowercase.
    icreateagentid = models.IntegerField(db_column='iCreateAgentID', blank=True, null=True)  # Field name made lowercase.
    bclearbatchafterpost = models.BooleanField(db_column='bClearBatchAfterPost')  # Field name made lowercase.
    ballowduplicateref = models.BooleanField(db_column='bAllowDuplicateRef')  # Field name made lowercase.
    bprintjournal = models.BooleanField(db_column='bPrintJournal')  # Field name made lowercase.
    inewlinerefopt = models.IntegerField(db_column='iNewLineRefOpt', blank=True, null=True)  # Field name made lowercase.
    cnewlinerefdef = models.CharField(db_column='cNewLineRefDef', max_length=20, blank=True, null=True)  # Field name made lowercase.
    bnewlinerefincr = models.BooleanField(db_column='bNewLineRefIncr')  # Field name made lowercase.
    inewlinedescopt = models.IntegerField(db_column='iNewLineDescOpt', blank=True, null=True)  # Field name made lowercase.
    cnewlinedescdef = models.CharField(db_column='cNewLineDescDef', max_length=40, blank=True, null=True)  # Field name made lowercase.
    bnewlinedescincr = models.BooleanField(db_column='bNewLineDescIncr')  # Field name made lowercase.
    inewlinewhfromopt = models.IntegerField(db_column='iNewLineWHFromOpt', blank=True, null=True)  # Field name made lowercase.
    inewlinewhfromdefid = models.IntegerField(db_column='iNewLineWHFromDefID', blank=True, null=True)  # Field name made lowercase.
    inewlinewhtoopt = models.IntegerField(db_column='iNewLineWHToOpt', blank=True, null=True)  # Field name made lowercase.
    inewlinewhtodefid = models.IntegerField(db_column='iNewLineWHToDefID', blank=True, null=True)  # Field name made lowercase.
    inewlineprojectopt = models.IntegerField(db_column='iNewLineProjectOpt', blank=True, null=True)  # Field name made lowercase.
    inewlineprojectdefid = models.IntegerField(db_column='iNewLineProjectDefID', blank=True, null=True)  # Field name made lowercase.
    cbatchrefno = models.CharField(db_column='cBatchRefNo', max_length=50, blank=True, null=True)  # Field name made lowercase.
    field_etblwhsetransferbatches_ibranchid = models.IntegerField(db_column='_etblWhseTransferBatches_iBranchID', blank=True, null=True)  # Field name made lowercase. Field renamed because it started with '_'.
    field_etblwhsetransferbatches_dcreateddate = models.DateTimeField(db_column='_etblWhseTransferBatches_dCreatedDate', blank=True, null=True)  # Field name made lowercase. Field renamed because it started with '_'.
    field_etblwhsetransferbatches_dmodifieddate = models.DateTimeField(db_column='_etblWhseTransferBatches_dModifiedDate', blank=True, null=True)  # Field name made lowercase. Field renamed because it started with '_'.
    field_etblwhsetransferbatches_icreatedbranchid = models.IntegerField(db_column='_etblWhseTransferBatches_iCreatedBranchID', blank=True, null=True)  # Field name made lowercase. Field renamed because it started with '_'.
    field_etblwhsetransferbatches_imodifiedbranchid = models.IntegerField(db_column='_etblWhseTransferBatches_iModifiedBranchID', blank=True, null=True)  # Field name made lowercase. Field renamed because it started with '_'.
    field_etblwhsetransferbatches_icreatedagentid = models.IntegerField(db_column='_etblWhseTransferBatches_iCreatedAgentID', blank=True, null=True)  # Field name made lowercase. Field renamed because it started with '_'.
    field_etblwhsetransferbatches_imodifiedagentid = models.IntegerField(db_column='_etblWhseTransferBatches_iModifiedAgentID', blank=True, null=True)  # Field name made lowercase. Field renamed because it started with '_'.
    field_etblwhsetransferbatches_ichangesetid = models.IntegerField(db_column='_etblWhseTransferBatches_iChangeSetID', blank=True, null=True)  # Field name made lowercase. Field renamed because it started with '_'.
    field_etblwhsetransferbatches_checksum = models.TextField(db_column='_etblWhseTransferBatches_Checksum', blank=True, null=True)  # Field name made lowercase. Field renamed because it started with '_'. This field type is a guess.

    class Meta:
        managed = False
        db_table = '_etblWhseTransferBatches'
