package com.github.lokiwooooo.domain;

import lombok.Getter;
import lombok.ToString;
import org.springframework.util.Assert;

import java.util.Objects;

@Getter
@ToString
public class Member {
    private String email;

    private String nickname;

    private String passwordHash;

    // getter를 만들지 않겠다.
//    @Getter(AccessLevel.NONE)
    private MemberStatus status;

    // entity의 상태가 변경되는건 특정 시점의 특정상태 (getter, setter 사용 X)
    // 상태변경은 한번에 일어나는게 좋음
    // java null을 근본적으로 못막음(= 코틀린은 가능함 '?')
    // JSR -> 정식스펙은 아님
    private Member(String email, String nickname, String passwordHash) {
        this.email = Objects.requireNonNull(email);
        this.nickname = Objects.requireNonNull(nickname);
        this.passwordHash = Objects.requireNonNull(passwordHash);
        this.status = MemberStatus.PENDING;
    }

    // 정적 팩터리 메서드 패턴을 이용해서 외부에서 실행하도록 함
    public static Member create(final String email, final String nickname, final String password, final PasswordEncoder passwordEncoder){
       return new Member(email, nickname, passwordEncoder.encode(password));
    }

    public void activate() {
        //의미의 경계가 달라지는 경우는 띄어쓰는게 보기 편함
        Assert.state(status == MemberStatus.PENDING, "PENDING 상태가 아닙니다.");

        this.status = MemberStatus.ACTIVE;
    }

    public void deactivate() {
        //의미의 경계가 달라지는 경우는 띄어쓰는게 보기 편함
        Assert.state(status == MemberStatus.ACTIVE, "ACTIVE 상태가 아닙니다.");

        this.status = MemberStatus.DEACTIVATED;
    }

    public boolean verifyPassword(String password, PasswordEncoder passwordEncoder) {
        return passwordEncoder.matches(password, this.passwordHash);
    }

    public void changeNickname(String nickname) {
        this.nickname = nickname;
    }

    public void changePassword(String password, PasswordEncoder passwordEncoder) {
        this.passwordHash = passwordEncoder.encode(password);
    }
}
