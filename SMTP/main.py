import smtplib

my_email = "ihavediedeverydaywaitingforu3@gmail.com"
password = "hpeb bttp tmzc ydzv"
to_email = "lalalala1000yearold@gmail.com"

with smtplib.SMTP("smtp.gmail.com") as connection:
    connection.starttls()
    connection.login(user=my_email, password=password)
    connection.sendmail(from_addr=my_email, to_addrs=to_email, msg="Subject:lalilalo\n\nThis is the body of new email. hE hE hE I am genioous and i knnowww iiittttttt heheheheheheheheheheeh lalalalala")
