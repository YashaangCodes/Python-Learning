import os

base_dir = os.getcwd()
target_dir = os.path.join(base_dir,'Concepts','File_IO')
os.chdir(target_dir)

a = os.listdir('Read_Write_Append')
print(a)
print(os.getcwd())