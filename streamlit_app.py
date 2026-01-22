import streamlit as st

st.title("🎈 My new app")
st.write(
    "Let's start building! For help and inspiration, head over to [docs.streamlit.io](https://docs.streamlit.io/)."
)
age = 20
price = 19.95
first_name = "gumpy"
is_online = False
print (age)
name = input ("what is your name? ")
print ("hello " + name)
birth_year = input ("enter your birth year")
age = 2020 - int (birth_year)
print(age)
first = float( input("First: "))
second = float (input("Second: "))
sum = first + second
print("Sum: " + str(sum))
course = "python for beggeners"
print(course.replace("y"))
