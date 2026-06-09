package com.example.nafld.service;

import com.example.nafld.dto.AuthRequest;
import com.example.nafld.model.Patient;
import com.example.nafld.repository.PatientRepository;
import com.example.nafld.util.SecurityUtil;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Service;

import java.util.Optional;

@Service
public class AuthService {

    private final PatientRepository patientRepository;
    private final SecurityUtil securityUtil;

    @Value("${app.security.tckn-pepper}")
    private String tcknPepper;

    public AuthService(PatientRepository patientRepository, SecurityUtil securityUtil) {
        this.patientRepository = patientRepository;
        this.securityUtil = securityUtil;
    }

    public String register(AuthRequest request) {
        String hashedTckn = securityUtil.hashTckn(request.getTckn(), tcknPepper);

        if (patientRepository.findByTckn(hashedTckn).isPresent()) {
            throw new IllegalArgumentException("Bu TCKN zaten sisteme kayitli!");
        }

        Patient newPatient = new Patient();
        newPatient.setTckn(hashedTckn);
        // Sifreyi kaydederken BCrypt kullaniyoruz
        newPatient.setPassword(securityUtil.hashPassword(request.getPassword()));

        patientRepository.save(newPatient);

        return "Basariyla kayit olundu.";
    }

    public boolean login(AuthRequest request) {
        String hashedTckn = securityUtil.hashTckn(request.getTckn(), tcknPepper);

        Optional<Patient> patientOpt = patientRepository.findByTckn(hashedTckn);
        if (patientOpt.isEmpty()) {
            throw new IllegalArgumentException("Kullanici bulunamadi veya hatali TCKN.");
        }

        Patient patient = patientOpt.get();
        
        // Gelen duz sifreyi, DB'deki BCrypt hash ile karsilastiriyoruz
        boolean isPasswordMatch = securityUtil.verifyPassword(request.getPassword(), patient.getPassword());

        if (!isPasswordMatch) {
            throw new IllegalArgumentException("Hatali sifre.");
        }

        return true;
    }
}
