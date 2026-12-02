package com.github.lokiwooooo.domain;

public class Member {
    private String email;

    private String nickname;

    private String passwordHash;

    private MemberStatus status;

    // entity의 상태가 변경되는건 특정 시점의 특정상태 (getter, setter 사용 X)
    // 상태변경은 한번에 일어나는게 좋음
    public Member(String email, String nickname, String passwordHash) {
        this.email = email;
        this.nickname = nickname;
        this.passwordHash = passwordHash;
        this.status = MemberStatus.PENDING;
    }

    public String getEmail() {
        return email;
    }

    public String getNickname() {
        return nickname;
    }

    public String getPasswordHash() {
        return passwordHash;
    }

    public MemberStatus getStatus() {
        return status;
    }
}
