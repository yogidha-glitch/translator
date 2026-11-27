 import { useEffect, useState } from "react";
import { apiFetch, clearTokens, getToken, setTokens } from "./api";
import "./App.css";

const LANGUAGES = [
  { code: "es", name: "Spanish" },
  { code: "fr", name: "French" },
  { code: "de", name: "German" },
  { code: "hi", name: "Hindi" },
  { code: "ta", name: "Tamil" },
  { code: "te", name: "Telugu" },
  { code: "ja", name: "Japanese" },
  { code: "ko", name: "Korean" },
  { code: "zh", name: "Chinese" },
  { code: "ar", name: "Arabic" },
  { code: "ru", name: "Russian" },
  { code: "it", name: "Italian" },
  { code: "pt", name: "Portuguese" },
];

export default function App() {
  const [page, setPage] = useState("translate");
  const [isLoggedIn, setIsLoggedIn] = useState(Boolean(getToken()));

  const [text, setText] = useState("");
  const [targetLang, setTargetLang] = useState("es");
  const [result, setResult] = useState("");
  const [cached, setCached] = useState(false);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const [username, setUsername] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [authMsg, setAuthMsg] = useState("");

  const [history, setHistory] = useState([]);
  const [historyLoading, setHistoryLoading] = useState(false);

  const handleTranslate = async (e) => {
    e.preventDefault();
    setError("");
    setResult("");
    setLoading(true);
    try {
      const data = await apiFetch("/translate/", {
        method: "POST",
        body: JSON.stringify({ text, target_lang: targetLang }),
      });
      setResult(data.translated_text);
      setCached(data.cached);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  const handleLogin = async (e) => {
    e.preventDefault();
    setAuthMsg("");
    try {
      const data = await apiFetch("/token/", {
        method: "POST",
        body: JSON.stringify({ username, password }),
      });
      setTokens(data.access, data.refresh);
      setIsLoggedIn(true);
      setUsername("");
      setPassword("");
      setPage("translate");
    } catch (err) {
      setAuthMsg(err.message);
    }
  };

  const handleRegister = async (e) => {
    e.preventDefault();
    setAuthMsg("");
    try {
      await apiFetch("/register/", {
        method: "POST",
        body: JSON.stringify({ username, email, password }),
      });
      setAuthMsg("Account created! Please log in.");
      setPage("login");
    } catch (err) {
      setAuthMsg(err.message);
    }
  };

  const handleLogout = () => {
    clearTokens();
    setIsLoggedIn(false);
    setHistory([]);
    setPage("translate");
  };

  const loadHistory = async () => {
    setHistoryLoading(true);
    setError("");
    try {
      const data = await apiFetch("/history/");
      setHistory(data.results || data);
    } catch (err) {
      setError(err.message);
    } finally {
      setHistoryLoading(false);
    }
  };

  const handleDeleteHistory = async (id) => {
    try {
      await apiFetch(`/history/${id}/`, { method: "DELETE" });
      setHistory((prev) => prev.filter((item) => item.id !== id));
    } catch (err) {
      setError(err.message);
    }
  };

  useEffect(() => {
    if (page === "history" && isLoggedIn) {
      loadHistory();
    }
  }, [page, isLoggedIn]);

  return (
    <div className="app-container">
      <nav className="navbar">
        <h1>AI Language Translator</h1>
        <div className="nav-links">
          <button onClick={() => setPage("translate")}>Translate</button>
          {isLoggedIn ? (
            <>
              <button onClick={() => setPage("history")}>History</button>
              <button onClick={handleLogout} className="btn-secondary">
                Logout
              </button>
            </>
          ) : (
            <>
              <button onClick={() => setPage("login")}>Login</button>
              <button onClick={() => setPage("register")}>Register</button>
            </>
          )}
        </div>
      </nav>

      {page === "translate" && (
        <div className="card">
          <h2>Translate Text</h2>
          <form onSubmit={handleTranslate}>
            <textarea
              rows="5"
              placeholder="Enter text to translate..."
              value={text}
              onChange={(e) => setText(e.target.value)}
              required
            />
            <div className="controls">
              <select
                value={targetLang}
                onChange={(e) => setTargetLang(e.target.value)}
              >
                {LANGUAGES.map((l) => (
                  <option key={l.code} value={l.code}>
                    {l.name} ({l.code})
                  </option>
                ))}
              </select>
              <button type="submit" disabled={loading}>
                {loading ? "Translating..." : "Translate"}
              </button>
            </div>
          </form>

          {error && <p className="error">{error}</p>}

          {result && (
            <div className="result-box">
              <div className="result-header">
                <strong>Translation</strong>
                {cached && <span className="badge">Cached</span>}
              </div>
              <p>{result}</p>
            </div>
          )}
        </div>
      )}

      {(page === "login" || page === "register") && (
        <div className="card">
          <h2>{page === "login" ? "Login" : "Create Account"}</h2>
          <form onSubmit={page === "login" ? handleLogin : handleRegister}>
            <input
              type="text"
              placeholder="Username"
              value={username}
              onChange={(e) => setUsername(e.target.value)}
              required
            />
            {page === "register" && (
              <input
                type="email"
                placeholder="Email (optional)"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
              />
            )}
            <input
              type="password"
              placeholder="Password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              required
            />
            <button type="submit">
              {page === "login" ? "Login" : "Register"}
            </button>
          </form>
          {authMsg && <p className="error">{authMsg}</p>}
        </div>
      )}

      {page === "history" && (
        <div className="card">
          <h2>Translation History</h2>
          {historyLoading && <p>Loading history...</p>}
          {error && <p className="error">{error}</p>}
          {!historyLoading && history.length === 0 && (
            <p>No saved translations yet.</p>
          )}
          <ul className="history-list">
            {history.map((item) => (
              <li key={item.id} className="history-item">
                <div>
                  <span className="badge">{item.target_lang}</span>
                  <p className="source">{item.source_text}</p>
                  <p className="translated">{item.translated_text}</p>
                </div>
                <button
                  className="btn-delete"
                  onClick={() => handleDeleteHistory(item.id)}
                >
                  Delete
                </button>
              </li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );
}