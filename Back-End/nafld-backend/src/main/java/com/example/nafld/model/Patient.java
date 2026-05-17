package com.example.nafld.model;

import jakarta.persistence.*;
import java.util.List;

@Entity // @ ile başlayan kısımlar springbootun ne yapması gerektiğini söyler
@Table(name = "patients") // patients adında bir tablo oluştur
public class Patient {

    @Id // id'yi primary key yap
    @GeneratedValue(strategy = GenerationType.IDENTITY) // id'yi otomatik artır
    private Long id;

    @Column(unique = true, nullable = false) // id'yi unique yap ve null değer almasın
    private String tckn; // Hashlenmis TCKN saklanacak

    @Column(nullable = false)
    private String password; // BCrypt hashli sifre saklanacak

    @OneToMany(mappedBy = "patient", cascade = CascadeType.ALL, fetch = FetchType.LAZY)
    private List<TestRecord> testRecords;

    public Patient() {
    }

    public Patient(String tckn) {
        this.tckn = tckn;
    }

    public Long getId() {
        return id;
    }

    public void setId(Long id) {
        this.id = id;
    }

    public String getTckn() {
        return tckn;
    }

    public void setTckn(String tckn) {
        this.tckn = tckn;
    }

    public String getPassword() {
        return password;
    }

    public void setPassword(String password) {
        this.password = password;
    }

    public List<TestRecord> getTestRecords() {
        return testRecords;
    }

    public void setTestRecords(List<TestRecord> testRecords) {
        this.testRecords = testRecords;
    }
}
