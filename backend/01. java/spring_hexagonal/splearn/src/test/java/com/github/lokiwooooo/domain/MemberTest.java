package com.github.lokiwooooo.domain;

import org.junit.jupiter.api.Assertions;
import org.junit.jupiter.api.Test;

import static org.assertj.core.api.Assertions.*;
import static org.assertj.core.api.Assertions.assertThat;
import static org.assertj.core.api.Assertions.assertThatThrownBy;
import static org.junit.jupiter.api.Assertions.*;

class MemberTest {

    @Test
    void createMember() {
        var member = new Member("toby@spring.com", "Toby", "secret");
        assertEquals(MemberStatus.PENDING, member.getStatus());
    }

    @Test
    void constructorNullCheck() {
        var member = new Member("toby@spring.com", "Toby", "secret");

        // npe 에러
        assertThatThrownBy(() -> new Member(null, "Toby", "secret"))
                .isInstanceOf(NullPointerException.class);
    }

    @Test
    void activate() {
        var member = new Member("toby", "Toby", "secret");
        member.activate();
        assertThat(member.getStatus()).isEqualTo(MemberStatus.ACTIVE);
    }

    @Test
    void activatedFail() {
        var member = new Member("toby", "Toby", "secret");
        member.activate();
        assertThatThrownBy(member::activate)
                .isInstanceOf(IllegalStateException.class);
    }
    
    @Test
    void deactivate() {
        //given
        var member = new Member("toby", "Toby", "secret");
        member.activate();

        //when
        member.deactivate();

        //then
        assertThat(member.getStatus()).isEqualTo(MemberStatus.DEACTIVATED);
    }

    @Test
    void deactivatedFail() {
        var member = new Member("toby", "Toby", "secret");

        assertThatThrownBy(member::deactivate)
                .isInstanceOf(IllegalStateException.class);

        member.activate();
        member.deactivate();

        assertThatThrownBy(member::deactivate)
                .isInstanceOf(IllegalStateException.class);

    }

}