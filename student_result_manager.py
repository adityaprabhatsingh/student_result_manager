student={

}
while True:
   print("--- welcome to student result manager ---")

   print("1. add student")
   print("2. view student")
   print("3. check result ")
   print("4.  exit ")

   choice=int(input("enter your choice:"))

   if choice=="1":
      name=input("enter student name:")
      marks=int(input("enter student marks:"))
      student[name]=marks
      print(f"student{name} added successfully")

   elif choice=="2":
      if not student:
         print("no student found")
      else:
         for name,marks in student.items():
            print(f"student name:{name},marks:{marks}")


   elif choice=="3":
      name=input("enter the student name to check the result :")
      if name in student:
         marks=student[name]
         if marks>=90:
            print(f"{name} got a grade A with a marks of {marks}")
         elif marks>=80:
            print(f"{name}got a grade B with a marks of {marks}")
         elif marks>=70:
            print(f"{name} got a grade C with a marks of {marks}")
         elif marks>=40 and marks<70:
            print(f"{name} got a grade D with a marks of {marks}")
         else:
            print(f"{name} got a grade F with a marks of {marks}")

   elif choice=="4":
        print("exiting the student result manager. Goodbye!")
        break
   



                  



        
         
       

      
    
        


      


