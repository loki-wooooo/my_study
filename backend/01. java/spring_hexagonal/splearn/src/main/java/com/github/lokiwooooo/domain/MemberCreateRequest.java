package com.github.lokiwooooo.domain;

// 불변오브젝트 사용시 좋음
// 사실상 final처럼 사용함
public record MemberCreateRequest(String email, String nickname, String password) {
}
