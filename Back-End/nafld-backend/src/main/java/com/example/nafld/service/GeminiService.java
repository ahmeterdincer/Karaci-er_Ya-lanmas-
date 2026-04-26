package com.example.nafld.service;

import com.example.nafld.dto.PatientDataDto;
import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.http.HttpHeaders;
import org.springframework.http.MediaType;
import org.springframework.stereotype.Service;
import org.springframework.web.client.RestClient;
import org.springframework.web.multipart.MultipartFile;

import java.util.Base64;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

@Service
public class GeminiService {

    @Value("${gemini.api.key}")
    private String apiKey;

    @Value("${gemini.api.url}")
    private String apiUrl;

    private final RestClient restClient;
    private final ObjectMapper objectMapper;

    public GeminiService(ObjectMapper objectMapper) {
        this.restClient = RestClient.create();
        this.objectMapper = objectMapper;
    }

    public PatientDataDto extractDataFromPdf(MultipartFile pdfFile) throws Exception {
        // 1. PDF dosyasini Base64 formatina cevir
        String base64Pdf = Base64.getEncoder().encodeToString(pdfFile.getBytes());

        // 2. Gemini'ye gonderecegimiz Prompt'u hazirla
        String prompt = "Sen uzman bir doktorsun. Asagidaki PDF tahlil sonucunu incele. " +
                "Eger bu dosya bir kan/idrar tahlili degilse veya tibbi bir belge degilse sadece 'INVALID_DOCUMENT' don. " +
                "Eger gecerli bir tahlil sonucuysa asagidaki JSON formatinda verileri cikarip gonder. Hicbir ek metin veya markdown formatlama (```json) kullanma, sadece saf JSON don. " +
                "Eksik veriler varsa onlari null yerine 0 veya ortalama mantikli bir deger olarak tahmin etme, sadece PDF'de ne yaziyorsa onu ver, yoksa 0 (veya int ise 0) don. " +
                "Istenen JSON formati: " +
                "{ \"age\": int, \"male\": int (1 erkek, 0 kadin), \"weight\": double, \"height\": double, " +
                "\"bmi\": double, \"chol\": double, \"dbp\": double, \"fib4\": double, \"hdl\": double, " +
                "\"sbp\": double, \"smoke\": int (1 evet, 0 hayir) }";

        // 3. Istek Govdesini (JSON) olustur
        Map<String, Object> textPart = new HashMap<>();
        textPart.put("text", prompt);

        Map<String, Object> inlineData = new HashMap<>();
        inlineData.put("mime_type", "application/pdf");
        inlineData.put("data", base64Pdf);

        Map<String, Object> dataPart = new HashMap<>();
        dataPart.put("inline_data", inlineData);

        Map<String, Object> content = new HashMap<>();
        content.put("parts", List.of(textPart, dataPart));

        Map<String, Object> requestBody = new HashMap<>();
        requestBody.put("contents", List.of(content));

        // 4. REST Isteğini gonder
        String responseBody = restClient.post()
                .uri(apiUrl + "?key=" + apiKey)
                .header(HttpHeaders.CONTENT_TYPE, MediaType.APPLICATION_JSON_VALUE)
                .body(requestBody)
                .retrieve()
                .body(String.class);

        // 5. Cevabi yorumla
        return parseGeminiResponse(responseBody);
    }

    private PatientDataDto parseGeminiResponse(String responseBody) throws Exception {
        JsonNode root = objectMapper.readTree(responseBody);
        JsonNode candidates = root.path("candidates");

        if (candidates.isEmpty()) {
            throw new RuntimeException("Gemini API'den bos yanit dondu.");
        }

        String textResponse = candidates.get(0)
                .path("content")
                .path("parts")
                .get(0)
                .path("text").asText().trim();

        if (textResponse.contains("INVALID_DOCUMENT")) {
            throw new IllegalArgumentException("Yuklenen dosya gecerli bir tahlil sonucu degil.");
        }
        
        // Bazen Gemini saf JSON donsun desek de markdown formatinda (```json ... ```) donebilir. Bunu temizliyoruz.
        if (textResponse.startsWith("```json")) {
            textResponse = textResponse.replace("```json", "").replace("```", "").trim();
        }

        return objectMapper.readValue(textResponse, PatientDataDto.class);
    }
}
