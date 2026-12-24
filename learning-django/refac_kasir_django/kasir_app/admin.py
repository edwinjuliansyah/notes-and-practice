from django.contrib import admin
from .models import Transaksi, DetailTransaksi, Menu, Kategori

# admin.site.register(Transaksi)
# admin.site.register(Menu)
# admin.site.register(Kategori)
# admin.site.register(DetailTransaksi)

admin.site.site_header = "Panel Admin Warkop Emun"
admin.site.site_title = "Panel Admin Warkop Emun"
admin.site.index_title = "Panel Admin Warkop Emun"

class DetailTransaksiInline(admin.TabularInline):
    model = DetailTransaksi
    extra = 1
    readonly_fields = ("id", "nama_menu_snapshot", "harga_satuan_snapshot", "jumlah_beli", "subtotal")

@admin.register(Kategori)
class KategoriAdmin(admin.ModelAdmin):
    list_display = ("id", "nama_kategori", "aktif")
    # search_fields = ("nama",)

@admin.register(Menu)
class MenuAdmin(admin.ModelAdmin):
    list_display = ("id", "kategori", "nama_menu", "harga", "stok", "aktif")
    # list_filter = ("kategori",)
    # search_fields = ("nama_menu",)

@admin.register(Transaksi)
class TransaksiAdmin(admin.ModelAdmin):
    list_display = ("id", "nomor_struk", "kasir", "nama_pembeli", "status", "total_belanja", "uang_bayar", "uang_kembalian", "dibuat_pada")
    inlines = [DetailTransaksiInline]