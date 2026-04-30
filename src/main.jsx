import React from "react";
import ReactDOM from "react-dom/client";
import "./i18n";
import "./styles.css";

class AppErrorBoundary extends React.Component {
  constructor(props) {
    super(props);
    this.state = { error: null };
  }

  static getDerivedStateFromError(error) {
    return { error };
  }

  componentDidCatch(error, errorInfo) {
    console.error("App render failed:", error, errorInfo);
  }

  render() {
    if (this.state.error) {
      return <BootError error={this.state.error} />;
    }

    return this.props.children;
  }
}

function BootError({ error }) {
  return (
    <div
      style={{
        minHeight: "100vh",
        display: "grid",
        placeItems: "center",
        padding: "24px",
        background:
          "radial-gradient(circle at top, rgba(232, 171, 94, 0.18), transparent 35%), linear-gradient(180deg, #140f1b 0%, #271629 48%, #100d16 100%)",
        color: "#fff7ec"
      }}
    >
      <div
        style={{
          width: "min(100%, 520px)",
          border: "1px solid rgba(255, 233, 198, 0.24)",
          borderRadius: "24px",
          padding: "24px",
          background: "rgba(23, 16, 28, 0.72)",
          boxShadow: "0 24px 60px rgba(0, 0, 0, 0.32)",
          textAlign: "center"
        }}
      >
        <h1 style={{ margin: "0 0 12px", fontSize: "1.5rem", color: "#e6c07b" }}>
          The Draw
        </h1>
        <p style={{ margin: 0, lineHeight: 1.7 }}>
          The app hit an unexpected error while loading.
        </p>
        {error?.message ? (
          <p
            style={{
              margin: "12px 0 0",
              fontSize: "0.95rem",
              color: "#f2d9b2",
              lineHeight: 1.6
            }}
          >
            {error.message}
          </p>
        ) : null}
      </div>
    </div>
  );
}

const rootElement = document.getElementById("root");
const root = ReactDOM.createRoot(rootElement);

import("./App")
  .then(({ default: App }) => {
    root.render(
      <React.StrictMode>
        <AppErrorBoundary>
          <App />
        </AppErrorBoundary>
      </React.StrictMode>
    );
  })
  .catch((error) => {
    console.error("App boot failed:", error);
    root.render(<BootError error={error} />);
  });
