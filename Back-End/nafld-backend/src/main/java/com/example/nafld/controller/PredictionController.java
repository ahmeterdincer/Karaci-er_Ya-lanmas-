package com.example.nafld.controller;

import com.example.nafld.dto.PatientDataDto;
import com.example.nafld.dto.PredictionResponseDto;
import com.example.nafld.model.TestRecord;
import com.example.nafld.service.GeminiService;
import com.example.nafld.service.PredictionService;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.multipart.MultipartFile;

import java.util.List;

@RestController
@RequestMapping("/api")
@CrossOrigin(origins = "*") // Frontend'in (React/Vue vb.) rahatca erisebilmesi icin CORS ayari
public class PredictionController {

    private final GeminiService geminiService;
    private final PredictionService predictionService;

    public PredictionController(GeminiService geminiService, PredictionService predictionService) {
        this.geminiService = geminiService;
        this.predictionService = predictionService;
    }

    @PostMapping("/predict")
    public ResponseEntity<?> predictLiverDisease(
            @RequestParam("tckn") String tckn,
            @RequestParam("file") MultipartFile pdfFile) {

        try {
            // 1. Asama: PDF'i Gemini'ye yolla ve verileri ayikla
            PatientDataDto extractedData = geminiService.extractDataFromPdf(pdfFile);

            // 2. Asama: Veritabanina bak, gecmisi hesapla ve Python modelinden tavsiye al
            PredictionResponseDto finalResult = predictionService.processPatientData(tckn, extractedData);

            // 3. Asama: Sonucu Frontend'e basariyla don
            return ResponseEntity.ok(finalResult);

        } catch (IllegalArgumentException e) {
            // INVALID_DOCUMENT durumu (Gecersiz PDF yuklendiyse)
            return ResponseEntity.status(HttpStatus.BAD_REQUEST).body(e.getMessage());
        } catch (Exception e) {
            // Diger bilinmeyen sunucu hatalari
            return ResponseEntity.status(HttpStatus.INTERNAL_SERVER_ERROR)
                    .body("Sunucu tarafinda bir hata olustu: " + e.getMessage());
        }
    }

    @GetMapping("/history")
    public ResponseEntity<?> getPatientHistory(@RequestParam("tckn") String tckn) {
        try {
            List<TestRecord> history = predictionService.getPatientHistory(tckn);
            return ResponseEntity.ok(history);
        } catch (IllegalArgumentException e) {
            return ResponseEntity.status(HttpStatus.NOT_FOUND).body(e.getMessage());
        } catch (Exception e) {
            return ResponseEntity.status(HttpStatus.INTERNAL_SERVER_ERROR)
                    .body("Sunucu tarafinda bir hata olustu: " + e.getMessage());
        }
    }
}
