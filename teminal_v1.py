import subprocess
import random
import os
os.system("clear")
while True:
  print("*********Hellow**********")
  print("Chose The formate :")
  print("1.H.225 to Apv")
  print("0.Exit")
  user_input1=input("Please enter your choice(1-0) :")
  if user_input1 == "1":
        while True:
               """This function is for to chose the name of the output file"""
              
               def file_name_check():
                        file_number = random.randrange(1,1000000000000)
                        file_namegen ="output_file"+str(file_number)+".mov"

                        with open("chash_file_name_check.txt","w") as file_Cash_namechack:
                         variable_chack_name=subprocess.run("ls -la ",shell=True,stdout=file_Cash_namechack,text=True)
  
                        with open("chash_file_name_check.txt","r",encoding="utf-8") as file_Cash_namechack1:
                         text = file_Cash_namechack1.read()
                         text_list = text.split()

                       ##print(text_list)
                         if file_namegen in text_list:
                               file_number2 = random.randrange(1,10000)
                               file_namegen2 ="output_file"+str(file_number)+".mov"
                               file_namegen = file_namegen2
                               return file_namegen
                         else:
                                file_namegen = file_namegen
                                return file_namegen 


               output_filename = file_name_check()
               variable = input("Please enter the input file path: ")



               with open("chash_file_name_check12.txt","w") as file_Cash_namechack12:
                variable_chack_name12=subprocess.run("ls -la ",shell=True,stdout=file_Cash_namechack12,text=True)
                  
               with open("chash_file_name_check12.txt","r",encoding="utf-8") as file_Cash_namechack12:
                 text = file_Cash_namechack12.read()
                 text_list2 = text.split()
                
               if variable in text_list2 :
                 p1 = subprocess.run(["ffmpeg", "-i", variable, "-c:v", "dnxhd", "-profile:v", "dnxhr_hq",
                      "-pix_fmt", "yuv422p", "-c:a", "pcm_s16le", output_filename],stdout=subprocess.PIPE)
                 print(p1.returncode)
                 os.remove("chash_file_name_check.txt")
                 os.remove("chash_file_name_check12.txt")
                 print("Do you want to continue:")
                 print("1.Yes")
                 print("2.No")
                 user_input2=input("Please enter your choice(1-0) :")
                 if user_input2 == "1":
                    continue
                 elif user_input2 == "2":
                    break
               else :
                   print("FILE DOSE NOT FOUND IN !!!! MAKE SURE THE PATH IS CORRECT")
                  
                   user_input9=input("Press Enter To contuinue or 0 to exit:")
                   if user_input9 == "0" :
                     break
                   else:    
                     continue

             
  elif user_input1 == "0":
         break
         os.system("clear")
         os.system("exit")
              
    
