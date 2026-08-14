package com.mani;

import java.util.Scanner;

public class PrimitiveDataTypes {
    public static void main(String args[]){
//        int rollno = 7;
//        char letter = 'a';
//        float marks = 65.5f;
//        double largeDecimalNumbers = 123654.8597;
//        long largeIntegers = 522698787945L;
//        boolean chack = false;
//        ctrl+/
        Scanner input = new Scanner(System.in);
        System.out.print("Enter roll Number: ");
        int rollno = input.nextInt();
        System.out.println("Your roll number : " + rollno);
        System.out.print("Enter character: ");
        String letter = input.next();
        System.out.println("letter is : " +letter);
        System.out.print("enter marks: ");
        float marks = input.nextFloat();
        System.out.println("marks : " + marks);



    }
}
