from menu import pmenu, pmulti, ptextbox
from filecreation import create_sub_folders, create_md  # keep if you’ll use them
import os

# ---- Static choices ----
SEMESTERS: list[str] = ["Summer", "Fall", "Spring", "Winter"]
COURSE_TYPES: list[str] = ["lecture", "lab"]
DEFAULT_FOLDERS: list[str] = [
    "Course Information",
    "Course Content",
    "Notes",
    "Project",
    "Revision",
    "Pasts",
]
COURSE_DAYS: list[str] = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
YES_NO: list[str] = ["yes", "no"]

def ask_course():
    ### in this method you will ask for course information then return the course data in 1 array/list

    # check course name and validate if it is there
    #TODO
    # ADD A CHECK IF THE NAME EXISTS ALREADY
    while True:
            course_name = ptextbox("💬 Type your course name: ").strip()
            if course_name:
                break
            print("Course name cannot be empty. Please type something.")


# 3) Course types (multi)
    types_header = "⚙️  Select course types (multi-choice)\n  Use SPACE to toggle and Enter to finish."
    selected_types = pmulti(COURSE_TYPES, types_header)
    if not selected_types:
        print("No type selected; defaulting to ['lecture'].")
        selected_types = ["lecture"]
    print("Selected course types:", selected_types)



# 4) Folders (optionally remove some)
    remove_header = "🔴 Do you want to remove any of the default folders?\n"+DEFAULT_FOLDERS
    remove_choice = pmenu(YES_NO, remove_header)
    if remove_choice == "yes":
        rm_header = "🗂️  Select folders to REMOVE (multi-choice)\n  SPACE to toggle, Enter to confirm."
        to_remove = set(pmulti(DEFAULT_FOLDERS, rm_header))
        final_folders = [f for f in DEFAULT_FOLDERS if f not in to_remove]
    else:
        final_folders = DEFAULT_FOLDERS[:]
    print("Final folders:", final_folders)


# 5) Days (multi)
    days_header = "🗓️  Select course days (multi-choice)\n  SPACE to toggle, Enter to finish."
    selected_days = pmulti(COURSE_DAYS, days_header)
    print("Selected days:", selected_days)



# 6) Optional: lab_exists derived from types
    lab_exists = "lab" in [t.lower() for t in selected_types]

# 7) Summarize + confirm
    confirm_header = (
        "✅ Confirm this setup?\n"
        f"Course: {course_name}\n"
        f"Semester: {selected_semester}\n"
        f"Types: {', '.join(selected_types)}\n"
        f"Days: {', '.join(selected_days) if selected_days else '—'}\n"
        f"Folders: {', '.join(final_folders)}\n"
    )
    
    do_create = pmenu(["Create", "Edit Again", "Quit"], confirm_header)



    if do_create == "Create":
        course_config = {
            "name": course_name,
            "semester": selected_semester,
            "types": selected_types,
            "days": selected_days,
            "folders": final_folders,
            "lab_exists": lab_exists,
        }
    print("Final course config:", course_config)

            # 🔧 Hook up your generators here (uncomment/adapt to your signatures):
            # try:
            #     Create_Course_Template(
            #         name=course_name,
            #         semester=selected_semester,
            #         folders=final_folders,
            #         types=selected_types,
            #         days=selected_days,
            #     )
            #     createmd(course_name, selected_semester)  # or whatever your function expects
            #     print("✅ Course template created.")
            # except Exception as e:
            #     print("❌ Failed to create course template:", e)

            # After creating one, ask to make another or quit








def main() -> None:
    if os.name == "nt":
        print("You're using Windows, aren't you... (This menu UI expects a Unix-like terminal)")
        return

    while True:
        # 1) Semester
        semester_header = "📚 Pick a semester\n  Use ↑/↓ to move and Enter to select."
        selected_semester = pmenu(SEMESTERS, semester_header)
        print("Selected semester:", selected_semester)

        # 2) Course name (empty-check)
        while True:
            course_name = ptextbox("💬 Type your course name: ").strip()
            if course_name:
                break
            print("Course name cannot be empty. Please type something.")

        # 3) Course types (multi)
        types_header = "⚙️  Select course types (multi-choice)\n  Use SPACE to toggle and Enter to finish."
        selected_types = pmulti(COURSE_TYPES, types_header)
        if not selected_types:
            print("No type selected; defaulting to ['lecture'].")
            selected_types = ["lecture"]
        print("Selected course types:", selected_types)

        # 4) Folders (optionally remove some)
        remove_header = "🔴 Do you want to remove any of the default folders?"
        remove_choice = pmenu(YES_NO, remove_header)
        if remove_choice == "yes":
            rm_header = "🗂️  Select folders to REMOVE (multi-choice)\n  SPACE to toggle, Enter to confirm."
            to_remove = set(pmulti(DEFAULT_FOLDERS, rm_header))
            final_folders = [f for f in DEFAULT_FOLDERS if f not in to_remove]
        else:
            final_folders = DEFAULT_FOLDERS[:]
        print("Final folders:", final_folders)

        # 5) Days (multi)
        days_header = "🗓️  Select course days (multi-choice)\n  SPACE to toggle, Enter to finish."
        selected_days = pmulti(COURSE_DAYS, days_header)
        print("Selected days:", selected_days)

        # 6) Optional: lab_exists derived from types
        lab_exists = "lab" in [t.lower() for t in selected_types]

        # 7) Summarize + confirm
        confirm_header = (
            "✅ Confirm this setup?\n"
            f"Course: {course_name}\n"
            f"Semester: {selected_semester}\n"
            f"Types: {', '.join(selected_types)}\n"
            f"Days: {', '.join(selected_days) if selected_days else '—'}\n"
            f"Folders: {', '.join(final_folders)}\n"
        )
        print(confirm_header)
        do_create = pmenu(["Create", "Edit Again", "Quit"], "hey")

        if do_create == "Create":
            course_config = {
                "name": course_name,
                "semester": selected_semester,
                "types": selected_types,
                "days": selected_days,
                "folders": final_folders,
                "lab_exists": lab_exists,
            }
            print("Final course config:", course_config)

            # 🔧 Hook up your generators here (uncomment/adapt to your signatures):
            # try:
            #     Create_Course_Template(
            #         name=course_name,
            #         semester=selected_semester,
            #         folders=final_folders,
            #         types=selected_types,
            #         days=selected_days,
            #     )
            #     createmd(course_name, selected_semester)  # or whatever your function expects
            #     print("✅ Course template created.")
            # except Exception as e:
            #     print("❌ Failed to create course template:", e)

            # After creating one, ask to make another or quit
            after_header = "Do you want to create another course?"
            again = pmenu(YES_NO, after_header)
            if again == "no":
                break

        elif do_create == "Edit Again":
            # loop back to top to re-enter details
            continue
        else:
            # Quit
            break

if __name__ == "__main__":
    main()
