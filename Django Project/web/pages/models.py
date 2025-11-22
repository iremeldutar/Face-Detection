from django.db import models
from datetime import datetime, timedelta


class Ogrenci(models.Model):
    student_id = models.CharField(max_length=50, primary_key=True)
    first_name = models.CharField(max_length=50, default='DEFAULT_CODE')
    last_name = models.CharField(max_length=50, default='DEFAULT_CODE')
    class_name = models.CharField(max_length=10, default='DEFAULT_CODE')
    username = models.CharField(max_length=50, unique=True, default='DEFAULT_CODE')
    password = models.CharField(max_length=50, default='DEFAULT_CODE')
    tc_no = models.CharField(max_length=11, unique=True, default='DEFAULT_CODE')
    image = models.ImageField(upload_to='students/', blank=True, null=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    class Meta:
        managed = True
        db_table = 'pages_ogrenci'


class Ogretmen(models.Model):
    teacher_id = models.CharField(max_length=50, primary_key=True)
    name = models.CharField(max_length=100, default='DEFAULT_CODE')
    username = models.CharField(max_length=50, unique=True, default='DEFAULT_CODE')
    password = models.CharField(max_length=50, default='DEFAULT_CODE')

    def __str__(self):
        return self.name

    class Meta:
        managed = True
        db_table = 'pages_ogretmen'


class DersProgrami(models.Model):
    
    DersKodu = models.CharField(max_length=100, primary_key=True)
    DersAdi = models.CharField(max_length=100, default='DEFAULT_CODE')
    Gun = models.CharField(max_length=20, blank=True, null=True, default='DEFAULT_CODE')
    BaslangicSaati = models.TimeField(blank=True, null=True)
    BitisSaati = models.TimeField(blank=True, null=True)
    Ogretmen = models.ForeignKey(Ogretmen, on_delete=models.CASCADE, related_name='dersler')
    Sinif = models.CharField(max_length=20, blank=True, null=True, default='DEFAULT_CODE')
    Ogrenci_Dersleri = models.ManyToManyField(Ogrenci)
    toplam_hafta = models.IntegerField(default=14)
    def is_active(self):
        
        now = datetime.now()
        return self.Gun == now.strftime('%A') and self.BaslangicSaati <= now.time() <= self.BitisSaati

    def __str__(self):
        return f"{self.DersAdi} - {self.Gun} {self.BaslangicSaati}-{self.BitisSaati}"

    class Meta:
        managed = True
        db_table = 'pages_dersprogrami'


class Yoklama(models.Model):
    yoklama_id = models.AutoField(primary_key=True)
    ders_programi = models.ForeignKey(DersProgrami, on_delete=models.CASCADE, related_name='yoklamalar')
    ogrenci = models.ForeignKey(Ogrenci, on_delete=models.CASCADE, related_name='yoklamalar')
    tarih = models.DateField(auto_now_add=True)
    durum = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.ders_programi.DersAdi} - {self.ogrenci.first_name} {self.ogrenci.last_name} ({'Katıldı' if self.durum else 'Katılmadı'})"

    class Meta:
        managed = True
        db_table = 'pages_yoklama'


class Devamsizlik(models.Model):
    ogrenci = models.ForeignKey(Ogrenci, on_delete=models.CASCADE, related_name='devamsizliklar')
    ders_programi = models.ForeignKey(DersProgrami, on_delete=models.CASCADE, related_name='devamsizliklar')
    devamsizlik_sayisi = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.ogrenci.first_name} {self.ogrenci.last_name} - {self.ders_programi.DersAdi} ({self.devamsizlik_sayisi} devamsızlık)"

    class Meta:
        unique_together = ('ogrenci', 'ders_programi')
        managed = True
        db_table = 'pages_devamsizlik'
    


class OgrenciFotograf(models.Model):
    ogrenci = models.ForeignKey(Ogrenci, on_delete=models.CASCADE, related_name='fotograflar', verbose_name="Öğrenci")
    fotograf = models.ImageField(upload_to='ogrenci_fotograflar/', verbose_name="Fotoğraf")
    eklenme_tarihi = models.DateTimeField(auto_now_add=True, verbose_name="Eklenme Tarihi")

    def __str__(self):
        return f"{self.ogrenci.first_name} {self.ogrenci.last_name} - Fotoğraf {self.id}"

    class Meta:
        verbose_name = "Öğrenci Fotoğrafı"
        verbose_name_plural = "Öğrenci Fotoğrafları"




