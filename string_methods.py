message = " Hello my name is ali"

message = message.upper() #upper methodu bütün harfleri büyük yapar!!!

print(message)

message = message.lower() # lower modhodu bütün harfleri küçük yapar!!!

print(message)

message = message.title() # title methodu ilk harfleri büyük yapar!!!

print(message)

message = message.capitalize() # capitalize methodu verilen string ifadenin sadece ilk farfini büyük yapar!!!

print(message)

message = message.strip() #strip methodu eğer string değerin başında boşluk varsa onu kaldırır!!!

print(message)

message = message.split() #split her boşlukta kelimeleri bölerek bize verir!!! parantez içine ne koyarsan ondan ayırır

print(message)

message = " ".join(message) # join methodu ayrı olan kelimeleri birleştirir önüne koyduğun tırnalar birşelmeden sonra kelimeler arasına gelicek olan karakterleri belirtmiş olursun!!!

print(message)

index = message.find("ali") # find methodu parantez içine yazılan kelime veya harfi bulup ilk indexini yazar

print(index)
print(message)

isFound = message.startswith("h") #startwith methodu verilen string in neyle başladığını true yada false olarak değerlendirir

print(isFound)

isFound = message.endswith("i") #endwith methodu verilen string in neyle bittiğini true yada false olarak değerlendirir

print(isFound)

message = message.replace("ali","veli") #replace methodu ilk verilen string'i bulup yerine 2.verilen stringi girer!!!

print(message)

message = message.center(100,"*") #center methodu yazının başında ve sonunda 50şer boşluk bırakır

print(message)