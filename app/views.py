from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
import csv
from app.models import *
def insert_bank(self):
    with open('C:\\Users\\SANTHOSH\\Desktop\\Flask\\sairam\\Scripts\\csvfiles_data\\app\\bank.csv')as FO:
        GIFO=csv.reader(FO)
        for i in GIFO:
            bn=i[0].strip()
            BO=Bank(bank_name=bn)
            BO.save()
        return HttpResponse('Bank Data is inserted successfully')
    
def insert_branch(self):
    with open('C:\\Users\\SANTHOSH\\Desktop\\Flask\\sairam\\Scripts\\csvfiles_data\\app\\branch1.csv')as FO:
        GIFO=csv.reader(FO)
        next(GIFO)
        for i in GIFO:
            bn=i[0]
            BO=Bank.objects.filter(bank_name=bn)
            if BO:
                ifs=i[1]
                br=i[2]
                ad=i[3]
                co=i[4]
                ci=[5]
                d=i[6]
                s=i[7]

                BRO=Branch(bank_name=BO[0],ifsc=ifs,branch=br,address=ad,contact=co,city=ci,district=d,state=s)
                BRO.save()
            
    return HttpResponse('Branch data is inserted successfully')