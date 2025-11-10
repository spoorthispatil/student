import sys
if len(sys.argv)==3:
  script_name=sys.argv[0]
  name=sys.argv[1]
  rollno=sys.argv[2]
  print("user provided inpuy values")
else:
  script_name=sys.argv[0]
  name="deepa"
  rollno="101"
  print("no input given using default values")
print("script name:",script_name)
print("student name:",name)
print("roll no.:",rollno)
