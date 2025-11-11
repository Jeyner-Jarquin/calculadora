import java.util.Scanner;

public class Calculadoracompl {

    public static double sumar(double a, double b) {
        return a + b;
    }

    public static double restar(double a, double b) {
        return a - b;
    }

    public static double multiplicar(double a, double b) {
        return a * b;
    }

    public static double dividir(double a, double b) {
        if (b == 0) {
            System.out.println("⚠️ No se puede dividir entre cero.");
            return 0;
        }
        return a / b;
    }

    public static double potencia(double base, double exponente) {
        return Math.pow(base, exponente);
    }

    public static double raiz(double numero) {
        if (numero < 0) {
            System.out.println("⚠️ No se puede sacar raíz de un número negativo.");
            return 0;
        }
        return Math.sqrt(numero);
    }

    public static double modulo(double a, double b) {
        return a % b;
    }

    // ---------- FUNCIÓN PRINCIPAL ----------
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int opcion;
        double num1, num2, resultado;

        // Bucle principal (se repite hasta que el usuario elija salir)
        do {
            System.out.println("\n===== CALCULADORA COMPLETA =====");
            System.out.println("1. Sumar");
            System.out.println("2. Restar");
            System.out.println("3. Multiplicar");
            System.out.println("4. Dividir");
            System.out.println("5. Potencia");
            System.out.println("6. Raíz cuadrada");
            System.out.println("7. Módulo (residuo)");
            System.out.println("8. Salir");
            System.out.print("Elige una opción: ");
            opcion = sc.nextInt();

            // Condiciones anidadas (según la opción elegida)
            if (opcion >= 1 && opcion <= 7) {
                // Algunas operaciones necesitan un solo número (raíz), otras dos
                if (opcion == 6) {
                    System.out.print("Ingresa un número: ");
                    num1 = sc.nextDouble();
                    resultado = raiz(num1);
                    System.out.println("Resultado: " + resultado);
                } else {
                    System.out.print("Ingresa el primer número: ");
                    num1 = sc.nextDouble();
                    System.out.print("Ingresa el segundo número: ");
                    num2 = sc.nextDouble();

                    // Condiciones anidadas para determinar la operación
                    if (opcion == 1) {
                        resultado = sumar(num1, num2);
                    } else if (opcion == 2) {
                        resultado = restar(num1, num2);
                    } else if (opcion == 3) {
                        resultado = multiplicar(num1, num2);
                    } else if (opcion == 4) {
                        resultado = dividir(num1, num2);
                    } else if (opcion == 5) {
                        resultado = potencia(num1, num2);
                    } else { // opción 7
                        resultado = modulo(num1, num2);
                    }

                    System.out.println("Resultado: " + resultado);
                }
            } else if (opcion == 8) {
                System.out.println("👋 Saliendo del programa...");
            } else {
                System.out.println("❌ Opción no válida. Inténtalo otra vez.");
            }

            // Pequeño bucle interno para continuar o salir
            if (opcion != 8) {
                System.out.println("\n¿Deseas realizar otra operación? (1=Sí / 0=No): ");
                int continuar = sc.nextInt();
                if (continuar == 0) {
                    opcion = 8;
                    System.out.println("👋 Gracias por usar la calculadora.");
                }
            }

        } while (opcion != 8);

        sc.close();
    }
}