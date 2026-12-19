package com.github.lokiwooooo.domain;

public interface PasswordEncoder {
    String encode(final String password);
    boolean matches(final String password, final String passwordHash);
}
