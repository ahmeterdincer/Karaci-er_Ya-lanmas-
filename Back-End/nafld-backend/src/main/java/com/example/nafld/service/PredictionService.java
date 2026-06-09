package com.example.nafld.service;

import com.example.nafld.dto.PatientDataDto;
import com.example.nafld.dto.PredictionRequestA;
import com.example.nafld.dto.PredictionRequestB;
import com.example.nafld.dto.PredictionResponseDto;
import com.example.nafld.model.Patient;
import com.example.nafld.model.TestRecord;
import com.example.nafld.repository.PatientRepository;
import com.example.nafld.repository.TestRecordRepository;
import com.example.nafld.util.SecurityUtil;
import jakarta.transaction.Transactional;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Service;

import java.time.LocalDateTime;
import java.time.temporal.ChronoUnit;
import java.util.List;
import java.util.Optional;

@Service
public class PredictionService {

    private final PatientRepository patientRepository;
    private final TestRecordRepository testRecordRepository;
    private final PythonIntegrationService pythonIntegrationService;
    private final SecurityUtil securityUtil;

    @Value("${app.security.tckn-pepper}")
    private String tcknPepper;

    public PredictionService(PatientRepository patientRepository,
                             TestRecordRepository testRecordRepository,
                             PythonIntegrationService pythonIntegrationService,
                             SecurityUtil securityUtil) {
        this.patientRepository = patientRepository;
        this.testRecordRepository = testRecordRepository;
        this.pythonIntegrationService = pythonIntegrationService;
        this.securityUtil = securityUtil;
    }

    @Transactional
    public PredictionResponseDto processPatientData(String tckn, PatientDataDto currentData) {
        String hashedTckn = securityUtil.hashTckn(tckn, tcknPepper);
        Optional<Patient> patientOpt = patientRepository.findByTckn(hashedTckn);

        if (patientOpt.isEmpty()) {
            throw new IllegalArgumentException("Hasta kaydi bulunamadi. Lutfen once sisteme kayit olun.");
        }

        Patient patient = patientOpt.get();
        PredictionResponseDto response;
        List<TestRecord> previousRecords = testRecordRepository.findByPatientIdOrderByRecordDateDesc(patient.getId());

        if (previousRecords.isEmpty()) {
            // SENARYO A: Hastanin sisteme ilk defa tahlil yuklemesi
            PredictionRequestA requestA = buildRequestA(currentData);
            response = pythonIntegrationService.predictScenarioA(requestA);
            saveTestRecord(patient, currentData, response);
        } else {
            // SENARYO B: Takipteki Hasta (Gecmis kaydi var)
            TestRecord lastRecord = previousRecords.get(0);
            
            int daysPassed = (int) ChronoUnit.DAYS.between(lastRecord.getRecordDate(), LocalDateTime.now());
            
            // Eger ayni gun icinde tekrar tahlil yuklerse ZeroDivisionError almamak icin:
            if (daysPassed == 0) daysPassed = 1;

            PredictionRequestB requestB = buildRequestB(currentData, lastRecord, daysPassed);
            response = pythonIntegrationService.predictScenarioB(requestB);

            saveTestRecord(patient, currentData, response);
        }

        return response;
    }

    public List<TestRecord> getPatientHistory(String tckn) {
        String hashedTckn = securityUtil.hashTckn(tckn, tcknPepper);
        Optional<Patient> patientOpt = patientRepository.findByTckn(hashedTckn);

        if (patientOpt.isEmpty()) {
            throw new IllegalArgumentException("Hasta kaydi bulunamadi.");
        }

        return testRecordRepository.findByPatientIdOrderByRecordDateDesc(patientOpt.get().getId());
    }

    private PredictionRequestA buildRequestA(PatientDataDto currentData) {
        PredictionRequestA req = new PredictionRequestA();
        populateBaseData(req, currentData);
        return req;
    }

    private PredictionRequestB buildRequestB(PatientDataDto currentData, TestRecord prevRecord, int daysPassed) {
        PredictionRequestB req = new PredictionRequestB();
        populateBaseData(req, currentData);

        // Zaman bilgisi
        req.setDays_passed(daysPassed);
        req.setPrev_days(0);

        // Gecmis Degerler
        req.setPrev_chol(prevRecord.getChol());
        req.setPrev_dbp(prevRecord.getDbp());
        req.setPrev_fib4(prevRecord.getFib4());
        req.setPrev_hdl(prevRecord.getHdl());
        req.setPrev_sbp(prevRecord.getSbp());
        req.setPrev_smoke(prevRecord.getSmoke());

        // Degisim Hizlari (Guncel - Gecmis) / Gecen_Gun
        req.setChol_change_rate((currentData.getChol() - prevRecord.getChol()) / daysPassed);
        req.setDbp_change_rate((currentData.getDbp() - prevRecord.getDbp()) / daysPassed);
        req.setFib4_change_rate((currentData.getFib4() - prevRecord.getFib4()) / daysPassed);
        req.setHdl_change_rate((currentData.getHdl() - prevRecord.getHdl()) / daysPassed);
        req.setSbp_change_rate((currentData.getSbp() - prevRecord.getSbp()) / daysPassed);
        req.setSmoke_change_rate((currentData.getSmoke() - prevRecord.getSmoke()) / daysPassed);

        return req;
    }

    private void populateBaseData(PredictionRequestA req, PatientDataDto data) {
        req.setAge(data.getAge());
        req.setMale(data.getMale());
        req.setWeight(data.getWeight());
        req.setHeight(data.getHeight());
        req.setBmi(data.getBmi());
        req.setChol(data.getChol());
        req.setDbp(data.getDbp());
        req.setFib4(data.getFib4());
        req.setHdl(data.getHdl());
        req.setSbp(data.getSbp());
        req.setSmoke(data.getSmoke());
    }

    private void saveTestRecord(Patient patient, PatientDataDto data, PredictionResponseDto response) {
        TestRecord record = new TestRecord();
        record.setPatient(patient);
        record.setAge(data.getAge());
        record.setMale(data.getMale());
        record.setWeight(data.getWeight());
        record.setHeight(data.getHeight());
        record.setBmi(data.getBmi());
        record.setChol(data.getChol());
        record.setDbp(data.getDbp());
        record.setFib4(data.getFib4());
        record.setHdl(data.getHdl());
        record.setSbp(data.getSbp());
        record.setSmoke(data.getSmoke());

        record.setRiskScorePercentage(response.getRisk_score_percentage());
        record.setStatus(response.getStatus());
        record.setAdvice(response.getAdvice());
        record.setModelUsed(response.getModel_used());

        testRecordRepository.save(record);
    }
}
