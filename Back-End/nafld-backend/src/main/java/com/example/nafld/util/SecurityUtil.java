package com.example.nafld.util;

import org.mindrot.jbcrypt.BCrypt;
import org.springframework.stereotype.Component;

import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;
import java.security.NoSuchAlgorithmException;

@Component
public class SecurityUtil {

    /**
     * TCKN bilgisini Deterministik olarak (SHA-256 + Pepper) hashler.
     * Boylece ayni TCKN her zaman ayni hashi uretir ve veritabaninda aranabilir olur.
     */
    public String hashTckn(String tckn, String pepper) {
        try {
            MessageDigest digest = MessageDigest.getInstance("SHA-256");
            // TCKN ve Pepper'i birlestirerek hashliyoruz
            String input = tckn + pepper;
            byte[] encodedhash = digest.digest(input.getBytes(StandardCharsets.UTF_8));
            return bytesToHex(encodedhash);
        } catch (NoSuchAlgorithmException e) {
            throw new RuntimeException("SHA-256 algoritmasi bulunamadi", e);
        }
    }

    /**
     * Sifreyi kirilmasi imkansiz olan BCrypt ile rastgele tuzlayarak hashler.
     * Veritabaninda aranmaz, sadece eslesme dogrulamasi icin kullanilir.
     */
    public String hashPassword(String plainPassword) {
        return BCrypt.hashpw(plainPassword, BCrypt.gensalt(12)); // Guc: 12
    }

    /**
     * Gelen duz sifrenin, veritabanindaki BCrypt hashi ile eslesip eslesmedigini kontrol eder.
     */
    public boolean verifyPassword(String plainPassword, String hashedPassword) {
        return BCrypt.checkpw(plainPassword, hashedPassword);
    }

    // Byte dizisini Hex String'e ceviren yardimci metod
    private String bytesToHex(byte[] hash) {
        StringBuilder hexString = new StringBuilder(2 * hash.length);
        for (int i = 0; i < hash.length; i++) {
            String hex = Integer.toHexString(0xff & hash[i]);
            if (hex.length() == 1) {
                hexString.append('0');
            }
            hexString.append(hex);
        }
        return hexString.toString();
    }
}
