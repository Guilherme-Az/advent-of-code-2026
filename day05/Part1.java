import java.io.IOException;
import java.util.List;
import java.util.ArrayList;

public class Part1{
    public static void main(String[] args) throws IOException{
        ReadOperations readOperations = new ReadOperations("input.txt");
        readOperations.addOperation(new Operation("skip"));
        List<Operation> operations = readOperations.getOperations();
        List<Integer> results = new ArrayList<>();
        int sum = 0;
        for(Operation op1: operations){
            for(Operation op2: operations){
                for(Operation op3: operations){
                    int currentResult = 0;
                    currentResult = op1.getResult(currentResult);
                    currentResult = op2.getResult(currentResult);
                    currentResult = op3.getResult(currentResult);
                    if (!results.contains(currentResult)){
                        results.add(currentResult);
                        sum += currentResult;
                    }
                }
            }
        }
        System.out.println(sum);
    }
}