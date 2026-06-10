const translations = {
    en: {
        languageLabel: "Language",
        projectTag: "Final Project • Algorithm Analysis and Design",
        subtitle: "A lightweight NoSQL database implemented with a custom Hash Table, collision handling, and performance analysis.",
        recordsMetric: "records",
        collisionsMetric: "collisions",
        loadFactorMetric: "load factor",
        insertTitle: "Insert / Update",
        keyPlaceholder: "Key, e.g. student_01",
        valuePlaceholder: 'Value, e.g. Danilo or {"name":"Danilo"}',
        saveRecordButton: "Save record",
        searchTitle: "Search",
        searchPlaceholder: "Type the key",
        searchButton: "Search",
        persistenceTitle: "Persistence",
        saveDatabaseButton: "Save to file",
        loadDatabaseButton: "Load from file",
        benchmarkButton: "Run benchmark",
        recordsTitle: "Stored records",
        refreshButton: "Refresh list",
        keyColumn: "Key",
        valueColumn: "Value",
        actionColumn: "Action",
        systemOutputTitle: "System output",
        removeButton: "Remove",
        noRecords: "No records stored yet.",
        systemStarted: "System started.",
        loadingBenchmark: "Running benchmark. This may take a few seconds...",
        recordSaved: "Record '{key}' saved successfully.",
        recordFound: "Search completed for key '{key}'.",
        recordNotFound: "Record not found.",
        recordDeleted: "Record '{key}' deleted.",
        databaseSaved: "Database saved to database.json.",
        databaseLoaded: "Database loaded from database.json.",
        benchmarkCompleted: "Benchmark completed. Charts were updated in the results folder.",
        benchmarkFailed: "Benchmark failed.",
        fieldsRequired: "Please fill in both key and value.",
        invalidInput: "Invalid input.",
        requestFailed: "Request failed. Please check the server.",
    },
    pt: {
        languageLabel: "Idioma",
        projectTag: "Projeto Final • Análise e Projeto de Algoritmos",
        subtitle: "Um mini banco de dados NoSQL implementado com Tabela Hash própria, tratamento de colisões e análise de desempenho.",
        recordsMetric: "registros",
        collisionsMetric: "colisões",
        loadFactorMetric: "fator de carga",
        insertTitle: "Inserir / Atualizar",
        keyPlaceholder: "Chave, ex: aluno_01",
        valuePlaceholder: 'Valor, ex: Danilo ou {"nome":"Danilo"}',
        saveRecordButton: "Salvar registro",
        searchTitle: "Buscar",
        searchPlaceholder: "Digite a chave",
        searchButton: "Buscar",
        persistenceTitle: "Persistência",
        saveDatabaseButton: "Salvar em arquivo",
        loadDatabaseButton: "Carregar arquivo",
        benchmarkButton: "Rodar benchmark",
        recordsTitle: "Registros armazenados",
        refreshButton: "Atualizar lista",
        keyColumn: "Chave",
        valueColumn: "Valor",
        actionColumn: "Ação",
        systemOutputTitle: "Saída do sistema",
        removeButton: "Remover",
        noRecords: "Nenhum registro armazenado ainda.",
        systemStarted: "Sistema iniciado.",
        loadingBenchmark: "Executando benchmark. Isso pode levar alguns segundos...",
        recordSaved: "Registro '{key}' salvo com sucesso.",
        recordFound: "Busca concluída para a chave '{key}'.",
        recordNotFound: "Registro não encontrado.",
        recordDeleted: "Registro '{key}' removido.",
        databaseSaved: "Banco salvo em database.json.",
        databaseLoaded: "Banco carregado de database.json.",
        benchmarkCompleted: "Benchmark executado com sucesso. Os gráficos foram atualizados na pasta results.",
        benchmarkFailed: "Falha ao executar o benchmark.",
        fieldsRequired: "Preencha a chave e o valor.",
        invalidInput: "Entrada inválida.",
        requestFailed: "Falha na requisição. Verifique o servidor.",
    },
    it: {
        languageLabel: "Lingua",
        projectTag: "Progetto Finale • Analisi e Progettazione di Algoritmi",
        subtitle: "Un database NoSQL leggero implementato con una Hash Table personalizzata, gestione delle collisioni e analisi delle prestazioni.",
        recordsMetric: "record",
        collisionsMetric: "collisioni",
        loadFactorMetric: "fattore di carico",
        insertTitle: "Inserisci / Aggiorna",
        keyPlaceholder: "Chiave, es: studente_01",
        valuePlaceholder: 'Valore, es: Danilo o {"nome":"Danilo"}',
        saveRecordButton: "Salva record",
        searchTitle: "Cerca",
        searchPlaceholder: "Digita la chiave",
        searchButton: "Cerca",
        persistenceTitle: "Persistenza",
        saveDatabaseButton: "Salva su file",
        loadDatabaseButton: "Carica da file",
        benchmarkButton: "Esegui benchmark",
        recordsTitle: "Record salvati",
        refreshButton: "Aggiorna lista",
        keyColumn: "Chiave",
        valueColumn: "Valore",
        actionColumn: "Azione",
        systemOutputTitle: "Output del sistema",
        removeButton: "Rimuovi",
        noRecords: "Nessun record salvato ancora.",
        systemStarted: "Sistema avviato.",
        loadingBenchmark: "Benchmark in esecuzione. Potrebbe richiedere alcuni secondi...",
        recordSaved: "Record '{key}' salvato con successo.",
        recordFound: "Ricerca completata per la chiave '{key}'.",
        recordNotFound: "Record non trovato.",
        recordDeleted: "Record '{key}' eliminato.",
        databaseSaved: "Database salvato in database.json.",
        databaseLoaded: "Database caricato da database.json.",
        benchmarkCompleted: "Benchmark completato. I grafici sono stati aggiornati nella cartella results.",
        benchmarkFailed: "Benchmark non riuscito.",
        fieldsRequired: "Compila sia la chiave sia il valore.",
        invalidInput: "Input non valido.",
        requestFailed: "Richiesta non riuscita. Controlla il server.",
    },
};

let currentLanguage = "en";

function translate(key, params = {}) {
    const dictionary = translations[currentLanguage] || translations.en;
    let text = dictionary[key] || translations.en[key] || key;

    Object.entries(params).forEach(([name, value]) => {
        text = text.split(`{${name}}`).join(String(value));
    });

    return text;
}

function applyLanguage(language) {
    currentLanguage = translations[language] ? language : "en";
    document.documentElement.lang = currentLanguage === "pt" ? "pt-BR" : currentLanguage;

    document.querySelectorAll("[data-i18n]").forEach((element) => {
        const key = element.getAttribute("data-i18n");
        element.textContent = translate(key);
    });

    document.querySelectorAll("[data-i18n-placeholder]").forEach((element) => {
        const key = element.getAttribute("data-i18n-placeholder");
        element.setAttribute("placeholder", translate(key));
    });
}

function formatValue(value) {
    if (typeof value === "string") {
        return value;
    }
    return JSON.stringify(value);
}

function messageFromResponse(data, fallbackKey) {
    const messageMap = {
        record_saved: "recordSaved",
        record_found: "recordFound",
        record_not_found: "recordNotFound",
        record_deleted: "recordDeleted",
        database_saved: "databaseSaved",
        database_loaded: "databaseLoaded",
        benchmark_completed: "benchmarkCompleted",
        benchmark_failed: "benchmarkFailed",
        fields_required: "fieldsRequired",
        invalid_input: "invalidInput",
    };

    const translationKey = messageMap[data.message_code] || fallbackKey;
    return translate(translationKey, {key: data.key || ""});
}

function log(message) {
    const box = document.getElementById("log");
    const now = new Date().toLocaleTimeString();
    box.textContent = `[${now}] ${message}\n` + box.textContent;
}

async function requestJson(url, options = {}) {
    const response = await fetch(url, options);
    const data = await response.json();
    return {response, data};
}

async function updateStats() {
    const {data} = await requestJson("/api/stats");

    document.getElementById("size").textContent = data.size ?? 0;
    document.getElementById("collisions").textContent = data.total_collisions ?? 0;
    document.getElementById("load").textContent = Number(data.load_factor ?? 0).toFixed(2);
}

async function insertItem() {
    const keyInput = document.getElementById("key");
    const valueInput = document.getElementById("value");

    try {
        const {data} = await requestJson("/api/insert", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({
                key: keyInput.value,
                value: valueInput.value,
            }),
        });

        log(messageFromResponse(data, "recordSaved"));

        if (data.success) {
            keyInput.value = "";
            valueInput.value = "";
            await loadItems();
        }
    } catch (error) {
        log(translate("requestFailed"));
    }
}

async function searchItem() {
    const key = document.getElementById("searchKey").value.trim();
    const result = document.getElementById("searchResult");

    try {
        const {data} = await requestJson(`/api/get/${encodeURIComponent(key)}`);

        if (data.success) {
            result.textContent = `${data.key}: ${formatValue(data.value)}`;
            log(messageFromResponse(data, "recordFound"));
        } else {
            result.textContent = translate("recordNotFound");
            log(messageFromResponse(data, "recordNotFound"));
        }
    } catch (error) {
        result.textContent = translate("recordNotFound");
        log(translate("recordNotFound"));
    }
}

async function deleteItem(key) {
    try {
        const {data} = await requestJson(`/api/delete/${encodeURIComponent(key)}`, {
            method: "DELETE",
        });

        log(messageFromResponse(data, "recordDeleted"));
        await loadItems();
    } catch (error) {
        log(translate("requestFailed"));
    }
}

function renderEmptyTable(table) {
    const row = document.createElement("tr");
    const cell = document.createElement("td");

    cell.colSpan = 3;
    cell.className = "empty-row";
    cell.textContent = translate("noRecords");
    row.appendChild(cell);
    table.appendChild(row);
}

function renderTableRow(table, item) {
    const row = document.createElement("tr");
    const keyCell = document.createElement("td");
    const valueCell = document.createElement("td");
    const actionCell = document.createElement("td");
    const removeButton = document.createElement("button");

    keyCell.textContent = item[0];
    valueCell.textContent = formatValue(item[1]);
    removeButton.textContent = translate("removeButton");
    removeButton.addEventListener("click", () => deleteItem(item[0]));

    actionCell.appendChild(removeButton);
    row.appendChild(keyCell);
    row.appendChild(valueCell);
    row.appendChild(actionCell);
    table.appendChild(row);
}

async function loadItems() {
    const {data} = await requestJson("/api/list");
    const table = document.getElementById("itemsTable");

    table.innerHTML = "";

    if (!data.items.length) {
        renderEmptyTable(table);
    } else {
        data.items.forEach((item) => renderTableRow(table, item));
    }

    await updateStats();
}

async function saveDatabase() {
    try {
        const {data} = await requestJson("/api/save", {method: "POST"});
        log(messageFromResponse(data, "databaseSaved"));
    } catch (error) {
        log(translate("requestFailed"));
    }
}

async function loadDatabase() {
    try {
        const {data} = await requestJson("/api/load", {method: "POST"});
        log(messageFromResponse(data, "databaseLoaded"));
        await loadItems();
    } catch (error) {
        log(translate("requestFailed"));
    }
}

async function runBenchmark() {
    log(translate("loadingBenchmark"));

    try {
        const {data} = await requestJson("/api/benchmark", {method: "POST"});
        log(messageFromResponse(data, "benchmarkCompleted"));
    } catch (error) {
        log(translate("benchmarkFailed"));
    }
}

document.addEventListener("DOMContentLoaded", async () => {
    const languageSelector = document.getElementById("languageSelector");

    languageSelector.value = "en";
    applyLanguage("en");
    document.getElementById("log").textContent = translate("systemStarted");

    languageSelector.addEventListener("change", async (event) => {
        applyLanguage(event.target.value);
        await loadItems();
    });

    await loadItems();
});
