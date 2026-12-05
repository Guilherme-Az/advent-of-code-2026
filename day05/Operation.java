public class Operation{
    private int _a;
    private String _operator;
    private int _b;

    public Operation(int a){
        _a = a;
    }

    public Operation(String operator){
        _operator = operator;   
    }

    public Operation(int a, String operator){
        _a = a;
        _operator = operator;
    }

    public Operation(int a, String operator, int b){
        _a = a;
        _operator = operator;
        _b = b;
    }

    public int getResult(int currentResult){
        switch(_operator){
            case null: // [A]
                currentResult = currentResult * 10 + _a;
                break;

            case "*": // [*A]
                currentResult *= _a;
                break;

            case "/": // [/A]
                currentResult /= _a;
                break;

            case "->": // [A -> B]
                String new_result = String.valueOf(currentResult);
                new_result = new_result.replace(String.valueOf(_a), String.valueOf(_b));
                currentResult = new_result.isEmpty() ? 0 : Integer.parseInt(new_result);
                break;

            case "oct": // [oct]
                currentResult = Integer.parseInt(Integer.toOctalString(currentResult));
                break;

            case "bksp": // [bksp]
                currentResult /= 10;
                break;
            
            default:
                break;
        }
        return currentResult;
    }
}