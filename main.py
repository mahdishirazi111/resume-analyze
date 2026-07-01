from pypdf import PdfReader
from skills import skills
import os




print(os.path.getsize("resume.pdf"))




file = "resume.pdf"
reader = PdfReader(open(file, "rb"))
text = ""

for page in reader.pages:
    text += page.extract_text()



found = []

for skill in skills:
    if skill.lower() in text.lower():
        
        found.append(skill+' ')



score = (len(found) / len(skills)) * 100


print("Found Skills:")
for item in found:
    print("-", item)




#print(f"\nMatch Score: {score:.0f}%")


job_file = "job.txt"

with open(job_file, "w") as file:
    file.writelines(found)
    
    file.close()

    
exit()


job_skills = []

for skill in skills:
    if skill.lower() in job_text.lower():
        job_skills.append(skill)


missing = []

for skill in job_skills:
    
    if skill not in found:
        missing.append(skill)


print("\nJob Skills:")
for item in job_skills:
    print("-", item)


print("\nMissing Skills:")
for item in missing:
    print("-", item)