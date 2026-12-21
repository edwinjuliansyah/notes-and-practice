from django.db import models
from django.conf import settings
from django.db.models import F, Q

class Kategori(models.Model):
    nama_kategori = models.CharField(max_length=100, unique=True)
    aktif = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'Kategori'
        verbose_name_plural = 'Kategori'
        ordering = ['nama_kategori']

    def __str__(self):
        return self.nama_kategori


class Menu(models.Model):
    kategori = models.ForeignKey(
        Kategori,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name='daftar_menu',
    )
    nama_menu = models.CharField(max_length=255, unique=True)
    harga = models.IntegerField()
    stok = models.IntegerField(default=0)
    aktif = models.BooleanField(default=True)
    diperbarui_pada = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Menu'
        verbose_name_plural = 'Menu'
        ordering = ['nama_menu']
        constraints = [
            models.CheckConstraint(
                condition=Q(harga__gt=0),
                name='menu_harga_positif',
            ),
            models.CheckConstraint(
                condition=Q(stok__gte=0),
                name='menu_stok_non_negatif',
            ),
        ]

    def __str__(self):
        return self.nama_menu


class Transaksi(models.Model):
    class Status(models.TextChoices):
        LUNAS = 'lunas', 'Lunas'
        DIBATALKAN = 'dibatalkan', 'Dibatalkan'

    nomor_struk = models.CharField(max_length=50, unique=True)
    kasir = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name='transaksi_dilayani',
    )
    nama_pembeli = models.CharField(max_length=100, default='pelanggan')
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.LUNAS,
    )
    total_belanja = models.IntegerField()
    uang_bayar = models.IntegerField()
    uang_kembalian = models.IntegerField()
    dibuat_pada = models.DateTimeField(auto_now_add=True)
    dibatalkan_oleh = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        on_delete=models.PROTECT,
        related_name='transaksi_dibatalkan',
    )
    dibatalkan_pada = models.DateTimeField(null=True, blank=True)
    alasan_pembatalan = models.CharField(max_length=255, blank=True, default='')

    class Meta:
        verbose_name = 'Transaksi'
        verbose_name_plural = 'Transaksi'
        ordering = ['-dibuat_pada']
        permissions = [
            ('batalkan_transaksi', 'Boleh membatalkan transaksi'),
            ('lihat_semua_transaksi', 'Boleh melihat semua transaksi dan laporan'),
        ]
        constraints = [
            models.CheckConstraint(
                condition=Q(total_belanja__gte=0),
                name='transaksi_total_non_negatif',
            ),
            models.CheckConstraint(
                condition=Q(uang_bayar__gte=0),
                name='transaksi_uang_bayar_non_negatif',
            ),
            models.CheckConstraint(
                condition=Q(uang_kembalian__gte=0),
                name='transaksi_kembalian_non_negatif',
            ),
            models.CheckConstraint(
                condition=Q(uang_bayar__gte=F('total_belanja')),
                name='transaksi_bayar_cukup',
            ),
        ]

    def __str__(self):
        return self.nomor_struk


class DetailTransaksi(models.Model):
    transaksi = models.ForeignKey(
        Transaksi,
        on_delete=models.PROTECT,
        related_name='detail_transaksi',
    )
    menu = models.ForeignKey(
        Menu,
        on_delete=models.PROTECT,
        related_name='riwayat_detail',
    )
    nama_menu_snapshot = models.CharField(max_length=255)
    harga_satuan_snapshot = models.IntegerField()
    jumlah_beli = models.IntegerField()
    subtotal = models.IntegerField()

    class Meta:
        verbose_name = 'Detail Transaksi'
        verbose_name_plural = 'Detail Transaksi'
        constraints = [
            models.UniqueConstraint(
                fields=['transaksi', 'menu'],
                name='unik_menu_pesanan',
            ),
            models.CheckConstraint(
                condition=Q(harga_satuan_snapshot__gt=0),
                name='detail_harga_positif',
            ),
            models.CheckConstraint(
                condition=Q(jumlah_beli__gte=1),
                name='detail_jumlah_minimal_satu',
            ),
            models.CheckConstraint(
                condition=Q(subtotal__gte=0),
                name='detail_subtotal_non_negatif',
            ),
        ]

    def __str__(self):
        return f'{self.jumlah_beli}x {self.nama_menu_snapshot}'