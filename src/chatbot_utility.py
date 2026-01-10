import os

working_dir=os.path.dirname(os.path.abspath(__file__))
parent_dir=os.path.dirname(working_dir)

def get_chapter_list(selected_subject):
    if selected_subject=="Biology":
        subject_name=selected_subject.lower()
        chapter_dir=f"{parent_dir}/Data_data/class_12/{subject_name}"
        chapter_list=os.listdir(chapter_dir)
        chapter_list=[x[:-4] for x in chapter_list] 
        chapter_list.sort(key=lambda x: int(x.split('.')[0]))
        return chapter_list
    

# chapters_list=get_chapter_list("Biology")
# print(chapters_list)