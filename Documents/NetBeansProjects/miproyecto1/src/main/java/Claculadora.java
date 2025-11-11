
import java.util.Scanner;

public class Claculadora {

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        double num1, num2, resultado;
        char operacion;
        System.out.println("Bienvenido a calculadora");
        System.out.println("presiona S para salir ");
        do {
            System.out.println("Ingresa tu primer numero");
            if (sc.hasNextDouble()) {
                num1 = sc.nextDouble();
            } else {
                String input = sc.next();
                if (input.equalsIgnoreCase("s")) {
                    System.out.println("saliendo del programa....");
                    break;
                } else {
                    System.out.println("Entrada invalida intentelo de nuevo");
                    continue;

                }
            }
            System.out.println("ingresa tu segundo numero ");
            if (sc.hasNextDouble()){
                num2 = sc.nextDouble();
            }else{
                String input = sc.next();
                if (input.equalsIgnoreCase("s")){
                    System.out.println("saliendo del programa...");
                    break;
                }else{
                    System.out.println("entrada invalida intente de nuevo");
                    continue;
                }
                   
                    
                }
            System.out.println("ingresa la operacion (+,-,*,/) o S para salir ");
            String opInput = sc.next();
            if (opInput.equalsIgnoreCase("s")){
                System.out.println("saliendo del programa");
                break;
            }
            operacion = opInput.charAt(0);
            switch (operacion ){
                case '+':
                    resultado = num1 + num2;
                    System.out.println("el resultado es " + resultado);
                    break;
                case '-':
                    resultado = num1 - num2;
                    System.out.println("el resultado es " + resultado);
                    break;
                case '*':
                    resultado = num1 * num2 ;
                    System.out.println("el resultado es " + resultado);
                    break;
                case '/':
                    if (num2 != 0){
                        resultado = num1 / num2;
                        System.out.println("resultado " + resultado);
                    }else{
                        System.out.println("error division entre 0 no permitida");
                    }
                    break;
                default :
                    System.out.println("opracion no valida intente de nuevo");
                    break;
                    
            }
            }while (true);
        sc.close();
        System.out.println("fin del programa");
          
    }

    }
