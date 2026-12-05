import java.nio.file.*;
import java.io.IOException;
import java.util.List;
import java.util.ArrayList;

public class ReadOperations{
    private List<Operation> _operations;

    public ReadOperations(String filename) throws IOException {
        _operations = new ArrayList<>();
        String text = Files.readString(Path.of(filename));

        int i = 0;
        while (i < text.length()) {
            if (text.charAt(i) == '[') {
                int end = text.indexOf(']', i);
                String content = text.substring(i + 1, end);
                _operations.add(parse(content));
                i = end + 1;
            } else {
                i++;
            }
        }
    }

    private Operation parse(String s){
        if (s.matches("\\d+")) {
            return new Operation(Integer.parseInt(s)); // [A]
        }
        else if (s.matches("\\d+->\\d+")) {
            String[] p = s.split("->");
            return new Operation(Integer.parseInt(p[0]), "->", Integer.parseInt(p[1])); // [A->B]
        }
        else if (s.matches("[*/]\\d+")) {
            return new Operation(Integer.parseInt(s.substring(1)), s.substring(0, 1));  // [*A] [/A]
        }
        return new Operation(s); // [oct] [bksp]
    }

    public List<Operation> getOperations(){
        return List.copyOf(_operations);
    }

    public void addOperation(Operation operation){
        _operations.add(operation);
    }
}