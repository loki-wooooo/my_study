package com.github.lokiwooooo.domain;

import java.util.regex.Pattern;

// VO 생성 - 자신을 검증하는 객체
public record Email(String address) {
    private static final Pattern EMAIL_REGEX = Pattern.compile("^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\\.[a-zA-Z]{2,}$");

    // record에서 괄호 ()를 생략하고 작성하는 컴팩트 생성자(Compact Constructor)입니다.
    // 데이터 검증(Validation)이나 정규화(Normalization)에만 집중할 수 있도록 설계
    public Email {
        // 생성자처럼 해당 내용을 검증을 만드면 됨
        if (!EMAIL_REGEX.matcher(address).matches()) {
            throw new IllegalArgumentException("이메일 형식이 바르지 않습니다.: " + address);
        }
    }
}
