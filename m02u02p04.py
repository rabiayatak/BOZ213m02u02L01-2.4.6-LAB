digits = [ '1111110',
           '0110000',
           '1101101',
           '1111001',
           '0110011',
           '1011011',
           '1011111',
           '1110000',
           '1111111',
           '1111011',
         ]


def print_number(num):
    # Ekrana yazdıracağımız 5 satırı başta boş string olarak tutuyoruz
    satirlar = ["", "", "", "", ""]
    
    # Sayının basamaklarını tek tek gezebilmek için stringe çeviriyoruz
    sayi_str = str(num)
    
    for ch in sayi_str:
        rakam = int(ch)
        kod = digits[rakam]
        
        # Rakamlar arasına 1 boşluk koymak için (ilk rakam hariç)
        for i in range(5):
            if satirlar[i] != "":
                satirlar[i] = satirlar[i] + " "
        
        # 1 rakamı örnek çıktıda tek sütun (#) olarak gösterildiği için ayrı kontrol ediyoruz
        if kod == '0110000':
            for i in range(5):
                satirlar[i] = satirlar[i] + "#"
        else:
            # Diğer rakamlar için 5 satır 3 sütunluk boş bir şablon oluşturuyoruz
            sekil = [
                [' ', ' ', ' '],
                [' ', ' ', ' '],
                [' ', ' ', ' '],
                [' ', ' ', ' '],
                [' ', ' ', ' ']
            ]
            
            # 7 segmentin (0'dan 6'ya) hangileri '1' ise ilgili yerlere '#' koyuyoruz
            if kod[0] == '1':  # Üst yatay
                sekil[0][0] = '#'
                sekil[0][1] = '#'
                sekil[0][2] = '#'
            if kod[1] == '1':  # Sağ üst dikey
                sekil[0][2] = '#'
                sekil[1][2] = '#'
                sekil[2][2] = '#'
            if kod[2] == '1':  # Sağ alt dikey
                sekil[2][2] = '#'
                sekil[3][2] = '#'
                sekil[4][2] = '#'
            if kod[3] == '1':  # Alt yatay
                sekil[4][0] = '#'
                sekil[4][1] = '#'
                sekil[4][2] = '#'
            if kod[4] == '1':  # Sol alt dikey
                sekil[2][0] = '#'
                sekil[3][0] = '#'
                sekil[4][0] = '#'
            if kod[5] == '1':  # Sol üst dikey
                sekil[0][0] = '#'
                sekil[1][0] = '#'
                sekil[2][0] = '#'
            if kod[6] == '1':  # Orta yatay
                sekil[2][0] = '#'
                sekil[2][1] = '#'
                sekil[2][2] = '#'
            
            # Oluşan 3 karakterlik satırları ana satırlara ekliyoruz
            for i in range(5):
                satirlar[i] = satirlar[i] + sekil[i][0] + sekil[i][1] + sekil[i][2]
    
    # En son 5 satırı alt alta ekrana yazdırıyoruz
    for satir in satirlar:
        print(satir)


print_number(int(input("Enter the number you wish to display: ")))
