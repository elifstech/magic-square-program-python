#kullanıcıdan tek sayı alıyoruz
n = int (input("Lutfen tek sayi giriniz: "))

#matrisleri oluşturuyoruz
kare=[]
#for döngüsü kullanıyoruz
for i in range(n):
    kare.append([0]*n)

#ilk sayıyı ortadaki sütun'a yerleştiriyoruz
satir = 0
sutun = n //2
kare [satir][sutun] = 1

#for ile 2'den n kareye kadar döngü kuruyoruz

for sayi in range(2, n*n+1):
    #bir yukarı bir sola git
    yeni_satir=satir -1
    yeni_sutun=sutun -1

    #yer yoksa aşağı inecek
    if yeni_satir <0:
        yeni_satir = n-1
    if yeni_sutun <0:
        yeni_sutun = n-1

    #eğer o hücre doluysa
    if kare [yeni_satir][yeni_sutun] !=0 :
        #bir altına gidecek
        yeni_satir=satir +1
        yeni_sutun=sutun
        #taşma kontrolu
        if yeni_satir >=n:
            yeni_satir=0
    
    #sayıyı yaz
    kare [yeni_satir][yeni_sutun] = sayi

    #yeni konumu güncelle
    satir, sutun = yeni_satir, yeni_sutun

#matrisi ekrana yazdır
for satir in kare:
    for hucre in satir:
        print(f"{hucre:3}", end="")
    print()