package com.example.nafld.model;

import jakarta.persistence.*;
import java.time.LocalDateTime;

@Entity
@Table(name = "test_records")
public class TestRecord {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "patient_id", nullable = false)
    @com.fasterxml.jackson.annotation.JsonIgnore
    private Patient patient;

    private LocalDateTime recordDate;

    // Tahlil Verileri
    private int age;
    private int male;
    private double weight;
    private double height;
    private double bmi;
    private double chol;
    private double dbp;
    private double fib4;
    private double hdl;
    private double sbp;
    private int smoke;

    // Python Modelinden Gelen Sonuclar (Opsiyonel olarak sonradan doldurulabilir)
    private Double riskScorePercentage;
    private Integer status;
    @Column(columnDefinition = "TEXT")
    private String advice;
    private String modelUsed;

    public TestRecord() {
        this.recordDate = LocalDateTime.now();
    }

    public Long getId() { return id; }
    public void setId(Long id) { this.id = id; }

    public Patient getPatient() { return patient; }
    public void setPatient(Patient patient) { this.patient = patient; }

    public LocalDateTime getRecordDate() { return recordDate; }
    public void setRecordDate(LocalDateTime recordDate) { this.recordDate = recordDate; }

    public int getAge() { return age; }
    public void setAge(int age) { this.age = age; }

    public int getMale() { return male; }
    public void setMale(int male) { this.male = male; }

    public double getWeight() { return weight; }
    public void setWeight(double weight) { this.weight = weight; }

    public double getHeight() { return height; }
    public void setHeight(double height) { this.height = height; }

    public double getBmi() { return bmi; }
    public void setBmi(double bmi) { this.bmi = bmi; }

    public double getChol() { return chol; }
    public void setChol(double chol) { this.chol = chol; }

    public double getDbp() { return dbp; }
    public void setDbp(double dbp) { this.dbp = dbp; }

    public double getFib4() { return fib4; }
    public void setFib4(double fib4) { this.fib4 = fib4; }

    public double getHdl() { return hdl; }
    public void setHdl(double hdl) { this.hdl = hdl; }

    public double getSbp() { return sbp; }
    public void setSbp(double sbp) { this.sbp = sbp; }

    public int getSmoke() { return smoke; }
    public void setSmoke(int smoke) { this.smoke = smoke; }

    public Double getRiskScorePercentage() { return riskScorePercentage; }
    public void setRiskScorePercentage(Double riskScorePercentage) { this.riskScorePercentage = riskScorePercentage; }

    public Integer getStatus() { return status; }
    public void setStatus(Integer status) { this.status = status; }

    public String getAdvice() { return advice; }
    public void setAdvice(String advice) { this.advice = advice; }

    public String getModelUsed() { return modelUsed; }
    public void setModelUsed(String modelUsed) { this.modelUsed = modelUsed; }
}
