package com.mani;

import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        System.out.println("HII mani");
        int i;
        for (i = 0; i < 10; i++) {
            System.out.println(i);
        }
        Scanner sc = new Scanner(System.in);
        System.out.print("enter name: ");
        String s = sc.next();
        System.out.println("name: " +s);
    }
}
