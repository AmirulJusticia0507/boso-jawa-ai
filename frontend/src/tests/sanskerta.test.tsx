import { render, screen, waitFor } from "@testing-library/react";
import { MemoryRouter } from "react-router-dom";
import { describe, expect, it, vi } from "vitest";
import Sanskerta from "../pages/Sanskerta";
import { AuthProvider } from "../contexts/AuthContext";

describe("Halaman Kamus Bahasa Sanskerta", () => {
  it("menampilkan entri kamus Sanskerta dan kategori dari API", async () => {
    const fetchMock = vi.fn(async (input: RequestInfo | URL) => {
      const url = String(input);
      if (url.includes("/api/v1/sanskerta/categories")) {
        return new Response(
          JSON.stringify({
            status: "success",
            total_entries: 1,
            categories: [{ name: "Filsafat & Etika", count: 1 }],
            word_classes: ["Nomina (Nāma)"],
          }),
          { status: 200, headers: { "Content-Type": "application/json" } },
        );
      }
      return new Response(
        JSON.stringify({
          status: "success",
          total: 1,
          page: 1,
          limit: 12,
          has_next: false,
          data: [
            {
              id: 1,
              devanagari: "धर्म",
              iast: "dharma",
              latin: "dharma",
              arti_indonesia: "kebenaran, kewajiban moral",
              serapan_jawa: "darma (budi pekerti)",
              kategori: "Filsafat & Etika",
              kelas_kata: "Nomina (Nāma)",
              akar_kata: "√dhṛ",
              contoh_kalimat: "Dharmo rakṣati rakṣitaḥ",
            },
          ],
        }),
        { status: 200, headers: { "Content-Type": "application/json" } },
      );
    });

    vi.stubGlobal("fetch", fetchMock);

    render(
      <MemoryRouter>
        <AuthProvider>
          <Sanskerta />
        </AuthProvider>
      </MemoryRouter>,
    );

    expect(screen.getByText("Kamus Bahasa Sanskerta")).toBeInTheDocument();

    await waitFor(() => {
      expect(screen.getByText("धर्म")).toBeInTheDocument();
      expect(screen.getByText("dharma")).toBeInTheDocument();
      expect(screen.getByText(/darma \(budi pekerti\)/i)).toBeInTheDocument();
    });

    vi.unstubAllGlobals();
  });
});
