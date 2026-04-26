package com.example.nafld.dto;

public class PatientDataDto {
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

    public PatientDataDto() {}

    // Getters
    public int getAge() { return age; }
    public int getMale() { return male; }
    public double getWeight() { return weight; }
    public double getHeight() { return height; }
    public double getBmi() { return bmi; }
    public double getChol() { return chol; }
    public double getDbp() { return dbp; }
    public double getFib4() { return fib4; }
    public double getHdl() { return hdl; }
    public double getSbp() { return sbp; }
    public int getSmoke() { return smoke; }

    // Setters
    public void setAge(int age) { this.age = age; }
    public void setMale(int male) { this.male = male; }
    public void setWeight(double weight) { this.weight = weight; }
    public void setHeight(double height) { this.height = height; }
    public void setBmi(double bmi) { this.bmi = bmi; }
    public void setChol(double chol) { this.chol = chol; }
    public void setDbp(double dbp) { this.dbp = dbp; }
    public void setFib4(double fib4) { this.fib4 = fib4; }
    public void setHdl(double hdl) { this.hdl = hdl; }
    public void setSbp(double sbp) { this.sbp = sbp; }
    public void setSmoke(int smoke) { this.smoke = smoke; }

    @Override
    public String toString() {
        return "PatientDataDto{" +
                "age=" + age +
                ", male=" + male +
                ", weight=" + weight +
                ", height=" + height +
                ", bmi=" + bmi +
                ", chol=" + chol +
                ", dbp=" + dbp +
                ", fib4=" + fib4 +
                ", hdl=" + hdl +
                ", sbp=" + sbp +
                ", smoke=" + smoke +
                '}';
    }
}
