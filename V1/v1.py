from menu import pmenu, pmulti, ptextbox, yesno
from filecreation import create_sub_folders, create_md , create_Base_md # imported for later use
import os

# ---------------------------
# Configurable / static data
# ---------------------------

lab_exists: bool = False  # derived later from selected types if needed (not used yet)

semesters: list[str] = ["summer", "Fall", "Spring", "winter"]

course_types: list[str] = ["lecture", "lab"]

course_folders: list[str] = [
    "Course Information",
    "Course Content",
    "Notes",
    "Project",
    "Revision",
    "Pasts",
]

# NOTE: 'Wednsday' is misspelled; consider 'Wednesday' if you want to fix it.
course_days: list[str] = [
    "Sunday",
    "Monday",
    "Tuesday",
    "Wednsday",
    "Thursday",
    "Friday",
    "Saturday",
]

yn: list[str] = ["yes", "no"]
# ---------------------------
# functions to stop repition 
# ---------------------------



# ---------------------------
# Main menu loop
# ---------------------------

menu_on: bool = True

while menu_on:
    if (os.name != "nt"):
        # Pick semester
        semester_header = (
            "📚 Pick a semester\n\t use arrow keys to move and 'enter' to continue "
        )
        selected_semester = pmenu(semesters, semester_header)
        print("Selected semester:", selected_semester)

        # Per-course entry loop (allows adding multiple courses)
        course_menu_on: bool = True
        while course_menu_on:
            # Course name input (free text)
            course_name = ptextbox("💬 Type your course name: ")
            print("You typed:", course_name)

            # Course types (multi-select)
            header_types = (
                "⚙️  Select course types (multi-choice)\n\t to select press 'space' and "
                "press 'enter' when you finish "
            )
            Course_selected_types = pmulti(course_types, header_types)
            print("Selected course types:", Course_selected_types)

            # Optionally remove default folders
            # (Simple yes/no, then multi-select which folders to remove)
            h = "🔴 do you want to remove one of these folders?\n "
            selected_types = pmenu(yn, h)
            print("Selected course types:", selected_types)

            if (selected_types == "yes"):
                h = "🔴 select the folders you want to remove ?\n "
                selected_types = pmulti(course_folders, h)
                print("Selected course types:", selected_types)

            # Course meeting days (multi-select)
            header_types = (
                "⚙️  Select course Days (multi-choice)\n\t to select press 'space' and "
                "press 'enter' when you finish "
            )
            selected_types = pmulti(course_days, header_types)
            print("Selected course types:", selected_types)

            # Continue or stop adding courses
            h = "🔴 do you want to add another course?\n "
            quit=yesno(h)

            if (quit == "no"):
                menu_on = False
                break

            # You can build a course template object here if needed:
            # course_Template: list[str] = [course_name, selected_semester, selected_types]

    else:
        # Non-UNIX terminals fallback message
        print("your are using windows aren't you...")

