package com.github.lokiwooooo.domain;

import org.junit.jupiter.api.Assertions;
import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.*;

class MemberTest {
    @Test
    void createMember() {
        var member = new Member("toby@spring.com", "Toby", "secret");

        assertEquals(MemberStatus.PENDING, member.getStatus());
    }

}