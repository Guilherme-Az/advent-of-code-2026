import java.io.IOException;
import java.util.List;
import java.util.ArrayDeque;
import java.util.Queue;

public class Part2{
    public static void main(String[] args) throws IOException{
        ReadOperations readOperations = new ReadOperations("input.txt");
        List<Operation> operations = readOperations.getOperations();
        long sum = 0;
        boolean[] seen = new boolean[10000];
        seen[0] = true;
        Queue<Integer> queue = new ArrayDeque<>();
        queue.add(0);
        while(!queue.isEmpty()){
            for (Operation op: operations){
                int next_result = op.getResult(queue.peek());
                if (next_result < 10000 && !seen[next_result]){
                    queue.add(next_result);
                    sum += next_result;
                    seen[next_result] = true;
                }
            }
            queue.poll();
        }

        System.out.println(sum);
    }
}