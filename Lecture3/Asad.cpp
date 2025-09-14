#include <iostream>
#include <string>
using namespace std;

// Define the structure for a student node
struct student_node {
    int roll_no;
    string name;
    float marks;
    student_node* next_student;
};

// Class to manage the circular linked list
class student_list {
private:
    student_node* first_student;

public:
    student_list() : first_student(nullptr) {}

    void add_start(int roll_no, const string& name, float marks) {
        student_node* new_student = new student_node{roll_no, name, marks, nullptr};
        if (first_student == nullptr) {
            first_student = new_student;
            first_student->next_student = first_student;
        } else {
            student_node* temp = first_student;
            while (temp->next_student != first_student) {
                temp = temp->next_student;
            }
            temp->next_student = new_student;
            new_student->next_student = first_student;
            first_student = new_student;
        }
    }

    void add_end(int roll_no, const string& name, float marks) {
        student_node* new_student = new student_node{roll_no, name, marks, nullptr};
        if (first_student == nullptr) {
            first_student = new_student;
            first_student->next_student = first_student;
        } else {
            student_node* temp = first_student;
            while (temp->next_student != first_student) {
                temp = temp->next_student;
            }
            temp->next_student = new_student;
            new_student->next_student = first_student;
        }
    }

    void add_middle(int pos, int roll_no, const string& name, float marks) {
        if (first_student == nullptr || pos <= 1) {
            cout << "invalid position or list is empty.\n";
            return;
        }
        student_node* new_student = new student_node{roll_no, name, marks, nullptr};
        student_node* temp = first_student;
        for (int i = 1; i < pos - 1; ++i) {
            temp = temp->next_student;
            if (temp == first_student) {
                cout << "position out of bounds.\n";
                return;
            }
        }
        new_student->next_student = temp->next_student;
        temp->next_student = new_student;
    }

    void delete_start() {
        if (first_student == nullptr) {
            cout << "list is empty.\n";
            return;
        }
        student_node* temp = first_student;
        if (first_student->next_student == first_student) {
            first_student = nullptr;
        } else {
            student_node* last = first_student;
            while (last->next_student != first_student) {
                last = last->next_student;
            }
            last->next_student = first_student->next_student;
            first_student = first_student->next_student;
        }
        delete temp;
    }

    void delete_end() {
        if (first_student == nullptr) {
            cout << "list is empty.\n";
            return;
        }
        student_node* temp = first_student;
        if (first_student->next_student == first_student) {
            first_student = nullptr;
        } else {
            student_node* prev = first_student;
            while (temp->next_student != first_student) {
                prev = temp;
                temp = temp->next_student;
            }
            prev->next_student = first_student;
        }
        delete temp;
    }

    void delete_middle(int pos) {
        if (first_student == nullptr || pos <= 1) {
            cout << "invalid position or list is empty.\n";
            return;
        }
        student_node* temp = first_student;
        student_node* prev = nullptr;
        for (int i = 1; i < pos; ++i) {
            prev = temp;
            temp = temp->next_student;
            if (temp == first_student) {
                cout << "position out of bounds.\n";
                return;
            }
        }
        prev->next_student = temp->next_student;
        delete temp;
    }

    void find_by_roll(int roll_no) {
        if (first_student == nullptr) {
            cout << "list is empty.\n";
            return;
        }
        student_node* temp = first_student;
        do {
            if (temp->roll_no == roll_no) {
                cout << "student found: roll no=" << temp->roll_no << ", name=" << temp->name << ", marks=" << temp->marks << "\n";
                return;
            }
            temp = temp->next_student;
        } while (temp != first_student);
        cout << "student not found.\n";
    }

    void update_data(int roll_no, const string& name, float marks) {
        if (first_student == nullptr) {
            cout << "list is empty.\n";
            return;
        }
        student_node* temp = first_student;
        do {
            if (temp->roll_no == roll_no) {
                temp->name = name;
                temp->marks = marks;
                cout << "student data updated.\n";
                return;
            }
            temp = temp->next_student;
        } while (temp != first_student);
        cout << "student not found.\n";
    }

    void sort_by_roll() {
        if (first_student == nullptr) return;
        student_node* i = first_student;
        student_node* j;
        int roll_no;
        string name;
        float marks;
        do {
            j = first_student;
            while (j->next_student != first_student) {
                if (j->roll_no > j->next_student->roll_no) {
                    roll_no = j->roll_no;
                    name = j->name;
                    marks = j->marks;
                    j->roll_no = j->next_student->roll_no;
                    j->name = j->next_student->name;
                    j->marks = j->next_student->marks;
                    j->next_student->roll_no = roll_no;
                    j->next_student->name = name;
                    j->next_student->marks = marks;
                }
                j = j->next_student;
            }
            i = i->next_student;
        } while (i->next_student != first_student);
    }

    void show_list() {
        if (first_student == nullptr) {
            cout << "list is empty.\n";
            return;
        }
        student_node* temp = first_student;
        do {
            cout << "roll no: " << temp->roll_no << ", name: " << temp->name << ", marks: " << temp->marks << "\n";
            temp = temp->next_student;
        } while (temp != first_student);
    }

    ~student_list() {
        if (first_student == nullptr) return;
        student_node* temp = first_student;
        student_node* next = first_student->next_student;
        while (next != first_student) {
            delete temp;
            temp = next;
            next = next->next_student;
        }
        delete temp;
    }
};

int main() {
    student_list my_list;
    int choice, roll_no, pos;
    string name;
    float marks;

    do {
        cout << "\nmenu:\n";
        cout << "1. add student at start\n";
        cout << "2. add student at end\n";
        cout << "3. add student in middle\n";
        cout << "4. remove student from start\n";
        cout << "5. remove student from end\n";
        cout << "6. remove student from middle\n";
        cout << "7. find student\n";
        cout << "8. change student data\n";
        cout << "9. sort students\n";
        cout << "10. show students\n";
        cout << "0. exit\n";
        cout << "enter your choice: ";
        cin >> choice;

        switch (choice) {
            case 1:
                cout << "enter roll no, name, and marks: ";
                cin >> roll_no >> name >> marks;
                my_list.add_start(roll_no, name, marks);
                break;
            case 2:
                cout << "enter roll no, name, and marks: ";
                cin >> roll_no >> name >> marks;
                my_list.add_end(roll_no, name, marks);
                break;
            case 3:
                cout << "enter position, roll no, name, and marks: ";
                cin >> pos >> roll_no >> name >> marks;
                my_list.add_middle(pos, roll_no, name, marks);
                break;
            case 4:
                my_list.delete_start();
                break;
            case 5:
                my_list.delete_end();
                break;
            case 6:
                cout << "enter position: ";
                cin >> pos;
                my_list.delete_middle(pos);
                break;
            case 7:
                cout << "enter roll no to find: ";
                cin >> roll_no;
                my_list.find_by_roll(roll_no);
                break;
            case 8:
                cout << "enter roll no, new name, and new marks: ";
                cin >> roll_no >> name >> marks;
                my_list.update_data(roll_no, name, marks);
                break;
            case 9:
                my_list.sort_by_roll();
                break;
            case 10:
                my_list.show_list();
                break;
            case 0:
                cout << "exiting...\n";
                break;
            default:
                cout << "invalid choice.\n";
        }
    } while (choice != 0);

    return 0;
}