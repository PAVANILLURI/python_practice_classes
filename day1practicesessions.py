#task1. Student Information Display 
'''print("Student Information Display ")
student_name="pavan"
student_age=22
student_qulification="MCA"
collage_name="vivakanandha pg collage"
location="hyderabad"
print("student name: ",student_name)
print("student age : ", student_age)
print("student qulification:",student_qulification)
print("collagename:",collage_name)
print("location of collage:",location)


#task 2 Student Marks Calculator 
print(" Student Marks Calculator ")
student="pavan kumar"
telugu=90
hindi=40
english=89
maths=50
science=98
print("student name :",student)
print("marks in telugu:",telugu)
print("marks in hindi :",hindi)
print("marks in english :",english)
print("marks in maths :",maths)
print("marks in science :",science)
total_marks=telugu+hindi+english+maths+science
print("total marks of the student :",total_marks)
avarage_marks=total_marks/5
print("avarage marks of the student :",avarage_marks)



#task3 Personal Profile Generator 
print("Personal Profile Generator ")
#Question: Write a Python program to collect
#  personal details from a user and display them in a properly formatted profile. 
Name=input("enter your name:" )
age=int(input("Enter your age: " ))
course_name=input("Enter your course name :" )
qulification=input("enter your heighest qulification")
location=input("Enter your current location:" )
print("-------------------------------------")
print("Name:", Name)
print("age :", age)
print("qulification :",qulification)
print("course :", course_name)
print("location:", location)'''

# DAY 1 MEDIUM LEVEL
#4. Shopping Bill Generator 
#Question: Write a Python program to generate a shopping bill for five products. 
# Accept the product names, quantities and prices from the user. 
# Calculate the individual product costs and display the final bill amount. 
'''print("Shopping Bill Generator ")
print("----------------------------------------")
#input of products

product1=input("enter your 1 product:" )
product2=input("enter your 2 product:" )
product3=input("enter your 3 product:" )
product4=input("enter your 4 product:" )
product5=input("enter your 5 product:" )


print("------------------------------------------------")


# input of products values

product1_value=int(input("enter 1 product values:",product1 ))
product2_value=int(input("enter 2 product values:",product2 ))
product3_value=int(input("enter 3 product values:",product3))
product4_value=int(input("enter 4 product values:" ,product4))
product5_value=int(input("enter 5 product values:", product5))
print("-----------------------------------------------------")
# input for product quentity

product1_quentity=int(input("enter 1 product quentity:", product1))
product2_quentity=int(input("enter 2 product quentity:" ,product2))
product3_quentity=int(input("enter 3 product quentity:" ,product3 ))
product4_quentity=int(input("enter 4 product quentity:" ,product4))
product5_quentity=int(input("enter 5 product quentity:" ,product5))
print("-----------------------------------------------------")

#billing according to product quntity based on product value

bill_amount1=product1_quentity*product1_value
bill_amount2=product2_quentity*product2_value
bill_amount3=product3_quentity*product3_value
bill_amount4=product4_quentity*product4_value
bill_amount5=product5_quentity*product5_value

# finnel products and their bill amounts

print("products and their bill amounts")
print("--------------------------------------")
print(product1, bill_amount1)
print(product2,bill_amount2)
print(product3,bill_amount3)
print(product4,bill_amount4)
print(product5,bill_amount5)
print("-------------------------------------")
finnal_bill_amount=bill_amount1+bill_amount2+bill_amount3+bill_amount4+bill_amount5
print("total bill amount : ", finnal_bill_amount)'''