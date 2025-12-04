products = [
    ["منتج 1", 10],
    ["منتج 2", 20],
    ["منتج 3", 30],
    ["منتج 4", 40],
    ["منتج 5", 50]
]

print("اختر رقم المنتج:")
for i in range(len(products)):
    print(f"{i+1} - {products[i][0]}")

num = input("اكتب الرقم: ")

if num.isdigit():
    num = int(num)
    if num >= 1 and num <= len(products):
        price = products[num - 1][1]
        total = price + price * 0.15
        print("سعر المنتج شامل الضريبة:", total)
    else:
        print("رقم غير صحيح")
else:
    print("الرجاء إدخال رقم فقط")