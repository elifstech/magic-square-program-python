# **Sihirli Kare Oluşturucu (Magic Square Generator)**
### Scroll down for English ###

## Türkçe README

### 📋 Proje Hakkında
Bu Python programı, kullanıcıdan alınan bir tek sayı boyutunda **"Sihirli Kare" (Magic Square)** oluşturur. Sihirli kare, her satır, her sütun ve her iki ana köşegenin toplamının eşit olduğu özel bir kare matristir.

### 🎯 Özellikler
- Kullanıcıdan tek sayı girişi alır
- La Loubère (köşegen) algoritmasını uygular
- Düzgün formatlanmış matris çıktısı üretir
- Taşma ve çakışma kontrolleri içerir

### Kurulum ve Çalıştırma

#### Gereksinimler
Python 3.x

#### Çalıştırma
python sihirli_kare.py


#### Örnek Çıktı

Lutfen tek sayi giriniz: 3
  8  1  6
  3  5  7
  4  9  2

### Matematiksel Arka Plan
**Sihirli Sabit Formülü:** M = n(n² + 1)/2

n=3 için: 3(9+1)/2 = 15 (tüm satır/sütun/köşegen toplamları)

### Algoritma (La Loubère Yöntemi)
1. İlk sayı (1) en üst satırın ortasına yerleştirilir
2. Her yeni sayı için: bir yukarı, bir sola
3. Taşma durumunda: karşı tarafa geç
4. Hücre doluysa: bir alt hücreye yerleştir

### Proje Yapısı

sihirli-kare-olusturucu/
├── sihirli_kare.py      # Ana program
└──  README.md            # Bu dosya


### Geliştirme
Kod, standart Python kütüphanelerini kullanır ve ek bağımlılık gerektirmez.

### Katkıda Bulunma
1. Bu depoyu fork edin
2. Yeni bir dal oluşturun (`git checkout -b yeni-ozellik`)
3. Değişikliklerinizi commit edin (`git commit -am 'Yeni özellik eklendi'`)
4. Dalınıza push edin (`git push origin yeni-ozellik`)
5. Pull Request oluşturun


---

## English README

### About the Project
This Python program creates a **"Magic Square"** of odd dimension based on user input. A magic square is a special square matrix where the sum of each row, each column, and both main diagonals are equal.

### Features
- Takes odd number input from user
- Implements La Loubère (diagonal) algorithm
- Produces properly formatted matrix output
- Includes overflow and collision checks

### Installation and Usage

#### Requirements
Python 3.x

#### Running

python magic_square.py


#### Sample Output

Please enter an odd number: 3
  8  1  6
  3  5  7
  4  9  2


### Mathematical Background
**Magic Constant Formula:** M = n(n² + 1)/2

For n=3: 3(9+1)/2 = 15 (all row/column/diagonal sums)

### Algorithm (La Loubère Method)
1. Place first number (1) in the middle of the top row
2. For each new number: move one up, one left
3. On overflow: wrap around to opposite side
4. If cell occupied: move directly below

### Project Structure
```
magic-square-generator/
├── magic_square.py     # Main program
├── README.md           # This file
├── .gitignore         # Git ignore file
└── LICENSE            # MIT License
```

### Development
The code uses standard Python libraries and requires no additional dependencies.

### Contributing
1. Fork this repository
2. Create a new branch (`git checkout -b new-feature`)
3. Commit your changes (`git commit -am 'Add new feature'`)
4. Push to the branch (`git push origin new-feature`)
5. Create a Pull Request

### License
This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.