from django.db import models
from django.conf import settings
from django.db.models import F, Q
class Kategori(models.Model):
    nama_kategori = models.CharField(max_length=100, unique=True)
    aktif = models.BooleanField(default=True)

class Menu(models.Model):
    kategori = models.ForeignKey(
        Kategori,
        null=True,
        on_delete=models.SET_NULL,
        related_name='fk_kategori_id_pk_kategori',
    )
    nama_menu = models.CharField(max_length=255, unique=True)
    harga = models.IntegerField()
    stok = models.IntegerField()
    aktif = models.BooleanField(default=True)
    diperbarui_pada = models.DateTimeField()

class Transaksi(models.Model):
    nomor_struk = models.CharField(max_length=50, unique=True)
    
    kasir = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name='transaksi_dilayani',
    )
    
    nama_pembeli = models.CharField(max_length=100, default='pelanggan')
    status = models.CharField(max_length=20, default='lunas')
    total_belanja = models.IntegerField()
    uang_bayar = models.IntegerField()
    uang_kembalian = models.IntegerField()
    dibuat_pada = models.DateTimeField()
    
    dibatalkan_oleh = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name='transaksi_dibatalkan'
    )
    
    dibatalkan_pada = models.DateTimeField(null=True)
    alasan_pembatalan = models.CharField(max_length=255, null=True)

class DetailTransaksi(models.Model):
    transaksi = models.ForeignKey(
        Transaksi,
        on_delete=models.PROTECT,
        related_name='fk_transaksi_id_pk_transaksi',
        null=True,
        blank=True,
    )
    menu = models.ForeignKey(
        Menu,
        on_delete=models.PROTECT,
        related_name='fk_menu_id_pk_menu',
    )
    class Meta:
        constraints = [models.UniqueConstraint(
            fields=['transaksi', 'menu'],
            name='unik_menu_pesanan',
        )]

    nama_menu_snapshot = models.CharField(max_length=255)
    harga_satuan_snapshot = models.IntegerField()
    jumlah_beli = models.IntegerField()
    subtotal = models.IntegerField()

    
