package com.example.nafld.dto;

public class AuthRequest {
    private String tckn;
    private String password;

    public String getTckn() { return tckn; }
    public void setTckn(String tckn) { this.tckn = tckn; }

    public String getPassword() { return password; }
    public void setPassword(String password) { this.password = password; }
}
