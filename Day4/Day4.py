print(" ".join(["Thirty","Days","Of","Python"]))
print(" ".join(["Coding","For","All"]))
company="Coding For All"
print(company)
print(len(company))
print(company.upper())
print(company.lower())
print(company.capitalize())
print(company.title())
print(company.swapcase())
print(company[0:6])
print(company.index("Coding"))
print(company.find("Coding"))
print("Coding" in company)
print(company.replace("Coding","Python"))
str1="Python for Everyone"
print(str1.replace("Everyone","All"))
print(company.split())
str2="Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon"
print(str2.split(", "))
print(company[0])
print(company.rfind("l"))
print(company[10])
acronym=""
splitCompany=company.split()
for word in splitCompany:
    firstLetter=word[0].upper()
    acronym=acronym+firstLetter
print(acronym)

acronym1=""
splitstr1=str1.split()
for words in splitstr1:
    first_letter=words[0].upper()
    acronym1=acronym1+first_letter
print(acronym1)
print(company.index("C"))
print(company.index("F"))
str3="Coding For All People"
print(str3.rfind("l"))

sentence="You cannot end a sentence with because because because is a conjunction"
print(sentence.find("because"))
print(sentence.rfind("because"))
print(sentence[31:54])
print(sentence.index("because"))