def yigindi(*args): return sum(args)
natija = yigindi(3, 5, 7, 2)print("Yig‘indi:", natija)
#N2
def katta_son(*args):
    eng_katta = args[0]
    for men_shanba_kuni_qoshimchaga_bordim in args:
        if men_shanba_kuni_qoshimchaga_bordim > eng_katta:
            eng_katta = men_shanba_kuni_qoshimchaga_bordim
    return eng_katta
print(katta_son(25,235,24,26,35,74,77,66,88,99,32,63,73))
#N3
args1=[312,12,5615,25,6,4,57]
kwrgs1=[243,462,42,742,263,3]
print(args1,kwrgs1)
#N4
def args_kwrgs(*args, **kwargs):
     for lorem in kwargs and args:
         print(f"--{lorem}: {kwargs(lorem)}")
         print(ism="otabek", yosh="13", fan="IT", hobbi="futbol oynash")
#N5
def malumot(*args):
    # map = str
    for matn in args:
        malumot = matn
    return 
print(malumot("Sobitjonov","OTABEK","yowm: 13","xobbiym:futbol oynash"))
#N6
def args_kwrgs(*args, **kwargs):
     for lorem in kwargs and args:
        print(f"--{lorem}: {kwargs(lorem)}")
        print(son1="32", son2="14", son3="64", son4="1.6")        
#N8
def args_kwrgs(*args, **kwargs):
     for lorem in kwargs and args:
         print(f"--{lorem}: {kwargs(lorem)}")
         print(ism="otabek", yosh="13", fan="IT", hobbi="futbol oynash")
#9
def umumiy_tolov(*args, **kwargs):
    chegirma = kwargs.get("chegirma", 0)
    jami = sum(args)
    chegirmali = jami - (jami * chegirma / 100)
    return chegirmali

print(umumiy_tolov(10000, 25000, 5000, chegirma=10))

#10
def salomlash(*args, **kwargs):
    salom = kwargs.get("salom mening ismim otabek")
    for ism in args:
        print(f"{salom}, {ism}!")

salomlash("islom", "behruz", "otabek", salom="salom")         