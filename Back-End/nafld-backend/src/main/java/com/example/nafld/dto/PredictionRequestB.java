package com.example.nafld.dto;

public class PredictionRequestB extends PredictionRequestA {
    // 2. Gecmis Zaman Bilgisi
    private int days_passed;
    private int prev_days = 0; // Default 0

    // 3. Bir Onceki Tahlil Degerleri
    private double prev_chol;
    private double prev_dbp;
    private double prev_fib4;
    private double prev_hdl;
    private double prev_sbp;
    private int prev_smoke;

    // 4. Degisim Hizlari (Rate of Change)
    private double chol_change_rate;
    private double dbp_change_rate;
    private double fib4_change_rate;
    private double hdl_change_rate;
    private double sbp_change_rate;
    private double smoke_change_rate;

    // Getters and Setters
    public int getDays_passed() { return days_passed; }
    public void setDays_passed(int days_passed) { this.days_passed = days_passed; }
    
    public int getPrev_days() { return prev_days; }
    public void setPrev_days(int prev_days) { this.prev_days = prev_days; }

    public double getPrev_chol() { return prev_chol; }
    public void setPrev_chol(double prev_chol) { this.prev_chol = prev_chol; }

    public double getPrev_dbp() { return prev_dbp; }
    public void setPrev_dbp(double prev_dbp) { this.prev_dbp = prev_dbp; }

    public double getPrev_fib4() { return prev_fib4; }
    public void setPrev_fib4(double prev_fib4) { this.prev_fib4 = prev_fib4; }

    public double getPrev_hdl() { return prev_hdl; }
    public void setPrev_hdl(double prev_hdl) { this.prev_hdl = prev_hdl; }

    public double getPrev_sbp() { return prev_sbp; }
    public void setPrev_sbp(double prev_sbp) { this.prev_sbp = prev_sbp; }

    public int getPrev_smoke() { return prev_smoke; }
    public void setPrev_smoke(int prev_smoke) { this.prev_smoke = prev_smoke; }

    public double getChol_change_rate() { return chol_change_rate; }
    public void setChol_change_rate(double chol_change_rate) { this.chol_change_rate = chol_change_rate; }

    public double getDbp_change_rate() { return dbp_change_rate; }
    public void setDbp_change_rate(double dbp_change_rate) { this.dbp_change_rate = dbp_change_rate; }

    public double getFib4_change_rate() { return fib4_change_rate; }
    public void setFib4_change_rate(double fib4_change_rate) { this.fib4_change_rate = fib4_change_rate; }

    public double getHdl_change_rate() { return hdl_change_rate; }
    public void setHdl_change_rate(double hdl_change_rate) { this.hdl_change_rate = hdl_change_rate; }

    public double getSbp_change_rate() { return sbp_change_rate; }
    public void setSbp_change_rate(double sbp_change_rate) { this.sbp_change_rate = sbp_change_rate; }

    public double getSmoke_change_rate() { return smoke_change_rate; }
    public void setSmoke_change_rate(double smoke_change_rate) { this.smoke_change_rate = smoke_change_rate; }
}
