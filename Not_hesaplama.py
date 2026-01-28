#Not girişleri
vize=float(input('vize notunu giriniz:'))
final=float(input('final notunu giriniz'))
#ortalama hesapla (vize%40,final%60)
ortalama=(vize*0.4)+(final*0.6)#Not girişleri
vize=float(input('vize notunu giriniz:'))
final=float(input('final notunu giriniz'))

#ortalama hesapla (vize%40,final%60)
ortalama=(vize*0.4)+(final*0.6)

#harf notu hesaplama
if ortalama >= 90:
    harf_notu = "AA"
elif ortalama >= 85:
    harf_notu = "BA"
elif ortalama >= 80:
    harf_notu = "BB"
elif ortalama >= 75:
    harf_notu = "CB"
elif ortalama >= 70:
    harf_notu = "CC"
elif ortalama >= 65:
    harf_notu = "DC"
elif ortalama >= 60:
    harf_notu = "DD"
elif ortalama >= 50:
    harf_notu = "FD"
else:
    harf_notu = "FF"

#sonuçları ekrana yazdırma
print('-----------------')
print('oralamanız:',ortalama)
print('harf notunuz:',harf_notu)

#geçme/kalma
if ortalama >= 50:
    print('sonuç:geçti')
else:
    print('sonuç:kaldı')


#harf notu hesaplama
if ortalama >= 90: 
    harf_notu = "AA"
elif ortalama >= 85:
    harf_notu = "BA"
elif ortalama >= 80:
    harf_notu = "BB"
elif ortalama >= 75:
    harf_notu = "CB"
elif ortalama >= 70:
    harf_notu = "CC"
elif ortalama >= 65:
    harf_notu = "DC"
elif ortalama >= 60:
    harf_notu = "DD"
elif ortalama >= 50:
    harf_notu = "FD"
else:
    harf_notu = "FF"
    
#sonuçları ekrana yazdırma
print('-----------------')
print('oralamanız:',ortalama)
print('harf notunuz:',harf_notu)

#geçme/kalma 
if ortalama >= 50:
    print('sonuç:geçti')
else:
    print('sonuç:kaldı')
    
    
