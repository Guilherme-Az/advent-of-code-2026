import java.io.IOException;
import java.util.Set;
import java.util.HashSet;
import java.util.List;
import java.util.ArrayDeque;
import java.util.Queue;

public class Part1{
    public static void main(String[] args) throws IOException{
        ReadOperations readOperations = new ReadOperations("input.txt");
        List<Operation> operations = readOperations.getOperations();
        Set<Integer> seen = new HashSet<>();
        Queue<int[]> queue = new ArrayDeque<>();
        queue.add(new int[]{0, 0});
        seen.add(0);
        long sum = 0;
        while(!queue.isEmpty()){
            if (queue.peek()[1] == 3){
                queue.poll();
                continue;
            }
            for (Operation op: operations){
                int next_result = op.getResult(queue.peek()[0]);
                if (!seen.contains(next_result)){
                    seen.add(next_result);
                    queue.add(new int[]{next_result, queue.peek()[1] + 1});
                    sum += next_result;
                }
            }
            queue.poll();
        }

        System.out.println(sum);
    }
}