import { defineConfig, loadEnv } from "vite";
import react from "@vitejs/plugin-react-swc";
import tailwindcss from "@tailwindcss/vite";

export default defineConfig(({ mode }) => {
  const env = loadEnv(mode, process.cwd(), "");
  const backendOrigin = env.VITE_BACKEND_ORIGIN ?? "http://localhost:8000";

  return {
    plugins: [react(), tailwindcss()],
    server: {
      proxy: {
        "/mailboxes": { target: backendOrigin, changeOrigin: true },
        "/messages": { target: backendOrigin, changeOrigin: true },
        "/send": { target: backendOrigin, changeOrigin: true },
      },
    },
  };
});
