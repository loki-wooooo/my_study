package com.github.lokiwooooo;

// spring 7에서 해당 내용 변경처리
//import org.springframework.lang.NonNull;
import org.jspecify.annotations.NonNull;

public class NonNullRunner {

    public static void main(String[] args) {
        String name = null;
        print(name);
    }

    static void print(@NonNull String name) {
        System.out.println(name);
    }
}
