package courses.engineeringdigest;

public class Test {
    static void main() {
        Student student = new Student(); // student object here is a reference variable for which memory is allocated in heap memory

        student.name = "Veeerr";
        student.address = "Gnadhidham";
        student.RollNumber = 035;
        student.standard = 4;
        System.out.println(student.name);


        String name = "Veer"; // string is a sequence of characters --> String is a class

    }
}
