// Independent scorer for the same-start improver test ("test B"). Written by the reviewing session from the definitions of the
// worlds and of the improver language; shares no code with the study and was written without reading the study's own scorer.
// usage: rescore FILE SECRET WORLDS TRIALS KIND...    prints one line per improver, kind and world: name lineage kind world gain
//        rescore selftest N                           prints gains for N random improvers, for comparison with the study's engine
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <fstream>
#include <iostream>
#include <map>
#include <memory>
#include <sstream>
#include <string>
#include <vector>
#include <algorithm>
namespace {
using u64 = uint64_t; using u32 = uint32_t; using Vec = std::vector<float>;
constexpr u64 GOLD = 0x9E3779B97F4A7C15ull;
class Stream {                                   // SplitMix64, as the study defines it
  u64 state;
 public:
  explicit Stream(u64 seed) : state(seed * GOLD + 0x1234567) { for (int i = 0; i < 4; i++) bits(); }
  u64 bits() { state += GOLD; u64 z = state; z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ull; z = (z ^ (z >> 27)) * 0x94D049BB133111EBull; return z ^ (z >> 31); }
  double unit() { return double(bits() >> 11) / 9007199254740992.0; }
  int below(int k) { return int(unit() * k); }
  double normal() { double a = unit(), b = unit(); return std::sqrt(-2 * std::log(1 - a)) * std::cos(6.283185307179586 * b); }
};
u64 combine(u64 a, u64 b) { return Stream(a ^ (b * 0xD6E8FEB86659FD93ull)).bits(); }
float clamp01(double x) { return x < 0 ? 0.f : x > 1 ? 1.f : float(x); }

struct Task { virtual ~Task() = default; virtual int size() const = 0; virtual int heldTrials() const = 0; virtual double once(const Vec&, Stream&) = 0; virtual void prepare(const Vec&) {} u64 id = 0;
  double held(const Vec& g) { Stream r(combine(id, 999)); prepare(g); double s = 0; for (int i = 0; i < heldTrials(); i++) s += once(g, r); return s / heldTrials(); } };

// kinds 0-2: find a program from four examples by random guessing; the artifact is the guessing policy
u32 wordOp(int o, u32 x) { const u32 M = 0xffff; switch (o) { case 0: return x ^ M; case 1: return ((x << 1) | (x >> 15)) & M; case 2: return (x << 3) & M; case 3: return x >> 2; case 4: return x ^ 0x5a5a; case 5: return ((x << 8) | (x >> 8)) & M; case 6: return (x + 1) & M; case 7: return x ^ (x >> 1);
  case 8: { u32 r = 0; for (int i = 0; i < 16; i++) r |= ((x >> i) & 1) << (15 - i); return r; } case 9: return x & 0x3ffc; case 10: return (x * 5) & M; } return x | 0x0101; }
u32 listOp(int o, u32 x) { int a[8], b[8]; for (int i = 0; i < 8; i++) a[i] = b[i] = (x >> (4 * i)) & 15; int top = *std::max_element(a, a + 8);
  if (o == 1) std::sort(b, b + 8);
  for (int i = 0; i < 8; i++) switch (o) { case 0: b[i] = a[7 - i]; break; case 1: break; case 2: b[i] = a[(i + 1) % 8]; break; case 3: b[i] = (a[i] + 1) % 16; break; case 4: b[i] = a[i] * 2 % 16; break;
    case 5: if (i) b[i] = (a[i] + b[i - 1]) % 16; break; case 6: b[i] = i == 0 ? a[7] : i == 7 ? a[0] : a[i]; break; case 7: b[i] = top - a[i]; break; case 8: if (i) b[i] = (a[i] - a[i - 1] + 16) % 16; break;
    case 9: b[i] = a[i ^ 1]; break; case 10: b[i] = a[i % 4]; break; default: b[i] = a[i] % 2 ? 0 : a[i]; }
  u32 r = 0; for (int i = 7; i >= 0; i--) r = r << 4 | u32(b[i]); return r; }
u32 numOp(int o, u32 x) { switch (o) { case 0: return (x + 7) % 997; case 1: return (x + 947) % 997; case 2: return 3 * x % 997; case 3: return x * x % 997; case 4: return (997 - x) % 997; case 5: return x / 2; case 6: return 10 * x % 997; case 7: return x % 100; case 8: return x / 10; case 9: return x < 500 ? x : 996 - x; case 10: return x * (x + 1) % 997; } return x ^ 1; }
struct Programs : Task {
  int kind; double opP[12], lenP[5]; int opTab[256], lenTab[16];
  Programs(int k, u64 s) : kind(k) { id = s; Stream r(combine(s, 77 + k)); double t = 0; for (double& p : opP) { p = std::pow(r.unit(), 5) + 0.002; t += p; } for (double& p : opP) p /= t;
    t = 0; for (int l = 0; l < 5; l++) { lenP[l] = l < 2 ? 0 : 0.2 + r.unit(); t += lenP[l]; } for (double& p : lenP) p /= t; }
  int size() const override { return 15; } int heldTrials() const override { return 500; }
  static int draw(const double* p, int n, Stream& r) { double u = r.unit(); for (int i = 0; i < n - 1; i++) { u -= p[i]; if (u < 0) return i; } return n - 1; }
  static void table(const float* g, int n, double slope, int cells, int* out, int shift) { double w[12], t = 0, edge = 0; for (int i = 0; i < n; i++) t += w[i] = std::exp(slope * (g[i] - 0.5)); int c = 0;
    for (int i = 0; i < n; i++) { edge += w[i] / t; while (c < cells && (c + .5) / cells < edge) out[c++] = i + shift; } while (c < cells) out[c++] = n - 1 + shift; }
  void prepare(const Vec& g) override { table(g.data(), 12, 8, 256, opTab, 0); table(g.data() + 12, 3, 6, 16, lenTab, 2); }
  u32 input(Stream& r) const { return kind == 0 ? r.below(65536) : kind == 1 ? u32(r.bits()) : r.below(997); }
  u32 run(const int* p, int n, u32 x) const { for (int i = 0; i < n; i++) x = kind == 0 ? wordOp(p[i], x) : kind == 1 ? listOp(p[i], x) : numOp(p[i], x); return x; }
  double once(const Vec&, Stream& r) override { u32 in[8], out[8];
    for (int attempt = 0; attempt < 20; attempt++) { int p[4], n = draw(lenP, 5, r); for (int i = 0; i < n; i++) p[i] = draw(opP, 12, r); bool varied = false; for (int i = 0; i < 8; i++) { in[i] = input(r); out[i] = run(p, n, in[i]); varied |= out[i] != out[0]; } if (varied) break; }
    for (int guess = 0; guess < 64; guess++) { u64 b = r.bits(); int n = lenTab[b & 15], p[4]; b >>= 8; for (int i = 0; i < n; i++, b >>= 8) p[i] = opTab[b & 255]; int right = 0; while (right < 8 && run(p, n, in[right]) == out[right]) right++; if (right >= 4) return right == 8; }
    return 0; } };
// kind 3: local search on random three-literal constraints
struct Constraints : Task { static constexpr int N = 24; int m; double lean; explicit Constraints(u64 s) { id = s; Stream r(combine(s, 303)); double a = r.unit(), b = r.unit(); m = int(N * (3.4 + 0.9 * a)); lean = 0.5 + 0.35 * b; }
  int size() const override { return 8; } int heldTrials() const override { return 300; }
  double once(const Vec& g, Stream& r) override { double noise = g[0], brk = 4 * (g[1] - .5), mk = 4 * (g[2] - .5), age = 4 * (g[3] - .5), freq = 4 * (g[4] - .5); int tabu = int(g[5] * 10), again = 5 + int(g[6] * 80);
    bool hidden[N], x[N]; for (bool& h : hidden) h = r.unit() < lean; std::vector<int> var(3 * m); std::vector<char> want(3 * m); int deg[N] = {0};
    for (int i = 0; i < m; i++) { bool ok = false; while (!ok) for (int j = 0; j < 3; j++) { bool dup; do { var[3 * i + j] = r.below(N); dup = false; for (int q = 0; q < j; q++) dup |= var[3 * i + q] == var[3 * i + j]; } while (dup); want[3 * i + j] = r.unit() < 0.5; ok |= hidden[var[3 * i + j]] == bool(want[3 * i + j]); } for (int j = 0; j < 3; j++) deg[var[3 * i + j]]++; }
    auto sat = [&](int i) { int c = 0; for (int j = 0; j < 3; j++) c += x[var[3 * i + j]] == bool(want[3 * i + j]); return c; };
    int last[N]; std::fill(last, last + N, -99); auto fresh = [&] { for (bool& v : x) v = r.unit() < 0.5; }; fresh();
    for (int f = 0; f <= 60; f++) { int bad = 0, c = -1; for (int i = 0; i < m; i++) if (!sat(i) && r.below(++bad) == 0) c = i; if (!bad) return 1; if (f == 60) return 0; if (f && f % again == 0) { fresh(); continue; }
      int v = -1; if (r.unit() < noise * g[7]) v = var[3 * c + r.below(3)]; else { double top = -1e18; for (int j = 0; j < 3; j++) { int u = var[3 * c + j], b = 0, k = 0; for (int i = 0; i < m; i++) for (int q = 0; q < 3; q++) if (var[3 * i + q] == u) { int s = sat(i); bool lit = x[u] == bool(want[3 * i + q]); b += lit && s == 1; k += !lit && s == 0; }
          double s = brk * b + mk * k + age * std::min(1.0, (f - last[u]) / 20.0) + freq * deg[u] / 10.0; s = s + 1e-3 * r.unit() - (f - last[u] <= tabu ? 3 : 0); if (s > top) { top = s; v = u; } } }
      x[v] = !x[v]; last[v] = f; }
    return 0; } };
// kind 4: order jobs on one machine
struct Jobs : Task { double tight, wide, tail; explicit Jobs(u64 s) { id = s; Stream r(combine(s, 404)); tight = 0.3 + 0.6 * r.unit(); wide = 0.2 + 0.8 * r.unit(); tail = 2 * r.unit(); }
  int size() const override { return 8; } int heldTrials() const override { return 300; }
  double once(const Vec& g, Stream& r) override { double p[14], w[14], d[14], a[7], sum = 0; for (int i = 0; i < 7; i++) a[i] = 4 * (g[i] - .5); for (int i = 0; i < 14; i++) { p[i] = 1 + r.below(20); w[i] = 1 + 9 * std::pow(r.unit(), 1 + tail); sum += p[i]; } for (int i = 0; i < 14; i++) d[i] = std::max(p[i], sum * (1 - tight) + sum * wide * (r.unit() - .5));
    double now = 0, plain = 0, cost = 0; for (int i = 0; i < 14; i++) { now += p[i]; plain += w[i] * std::max(0.0, now - d[i]); } now = 0; std::vector<int> left; for (int i = 0; i < 14; i++) left.push_back(i);
    while (!left.empty()) { size_t pick = 0; double top = -1e18; for (size_t q = 0; q < left.size(); q++) { int i = left[q]; double slack = d[i] - now - p[i]; double s = a[0] * w[i] / 5 + a[1] * p[i] / 10 + a[2] * w[i] / p[i] + a[3] * d[i] / sum + a[4] * slack / sum + a[5] * (slack < 0) + a[6] * w[i] / p[i] * std::exp(-std::max(0.0, slack) / (10 * (0.1 + g[7]))); if (s > top) { top = s; pick = q; } } int i = left[pick]; left.erase(left.begin() + pick); now += p[i]; cost += w[i] * std::max(0.0, now - d[i]); }
    return plain > 0 ? std::max(0.0, std::min(1.0, 1 - cost / plain)) : 1; } };
std::unique_ptr<Task> build(int kind, u64 s) { if (kind == 3) return std::make_unique<Constraints>(s); if (kind == 4) return std::make_unique<Jobs>(s); return std::make_unique<Programs>(kind, s); }

// the improver language: ten instructions with one argument each, an archive size and a caution level
struct Entry { Vec g; double sum = 0, sq = 0; int n = 0; double mean() const { return n ? sum / n : -1e9; } double err() const { if (n < 2) return .5; double v = (sq - sum * sum / n) / (n - 1); return std::sqrt((v > 0 ? v : 0) / n + 1.0 / (4.0 * n * n)); } double low(double c) const { return n ? mean() - c * err() : -1e9; } void forget() { n = 0; sum = sq = 0; } };
Vec improveWith(const Vec& P, Task& q, int budget, Stream& r) { const int D = q.size(); const size_t room = 2 + int(P[20] * 13.99); const double caution = 2 * P[21]; double scale = .3; int left = budget; bool kept = false; size_t parent = 0; std::vector<Entry> pool(1); pool[0].g = Vec(D, .5f);
  auto measure = [&](Entry& e, int k) { k = std::min(k, left); if (k <= 0) return; left -= k; q.prepare(e.g); for (int i = 0; i < k; i++) { double y = q.once(e.g, r); e.sum += y; e.sq += y * y; e.n++; } };
  auto champion = [&] { size_t b = 0; for (size_t i = 1; i < pool.size(); i++) if (pool[i].low(caution) > pool[b].low(caution)) b = i; return b; };
  measure(pool[0], 8); Entry cur = pool[0]; auto load = [&](size_t j) { parent = j; cur = Entry(); cur.g = pool[j].g; };
  while (left > 0) { const int start = left; for (int line = 0; line < 10 && left > 0; line++) { const int op = std::min(int(P[2 * line] * 16), 15); const double a = P[2 * line + 1]; bool stop = false;
      if (op == 1) load(champion()); else if (op == 2) load(r.below(int(pool.size())));
      else if (op == 3) { std::vector<size_t> ix(pool.size()); for (size_t j = 0; j < ix.size(); j++) ix[j] = j; std::stable_sort(ix.begin(), ix.end(), [&](size_t x, size_t y) { return pool[x].low(caution) > pool[y].low(caution); }); size_t at = size_t(std::pow(r.unit(), 1 + 4 * a) * ix.size()); load(ix[std::min(ix.size() - 1, at)]); }
      else if (op == 4) { int j = r.below(D); cur.g[j] = clamp01(cur.g[j] + r.normal() * scale * 2 * a); cur.forget(); }
      else if (op == 5) { double p = (1 + a * a * D) / D; for (int j = 0; j < D; j++) if (r.unit() < p) cur.g[j] = clamp01(cur.g[j] + r.normal() * scale); cur.forget(); }
      else if (op == 6) { for (int k = 1 + int(a * a * D / 2); k > 0; k--) { float z = float(r.unit()); cur.g[r.below(D)] = z; } cur.forget(); }
      else if (op == 7) { const Vec& h = pool[r.below(int(pool.size()))].g; for (int j = 0; j < D; j++) if (r.unit() < a) cur.g[j] = h[j]; cur.forget(); }
      else if (op == 8) { const Vec& h = pool[champion()].g; const Vec& w = pool[r.below(int(pool.size()))].g; for (int j = 0; j < D; j++) cur.g[j] = clamp01(cur.g[j] + a * (h[j] - w[j])); cur.forget(); }
      else if (op == 9) measure(cur, 1 + int(a * a * 64));
      else if (op == 10) { if (cur.n && pool[parent].n && cur.mean() < pool[parent].mean() - 2 * a * cur.err()) { stop = true; kept = false; } }
      else if (op == 11) { if (cur.n) { kept = cur.mean() > pool[parent].mean(); if (pool.size() < room) pool.push_back(cur); else { size_t w = 0; for (size_t j = 1; j < pool.size(); j++) if (pool[j].low(caution) < pool[w].low(caution)) w = j; if (cur.low(caution) > pool[w].low(caution)) pool[w] = cur; } } }
      else if (op == 12) { if (cur.n) { double z = std::sqrt(cur.err() * cur.err() + pool[parent].err() * pool[parent].err()); kept = cur.mean() > pool[parent].mean() + 2 * a * z; if (kept) pool[parent] = cur; } }
      else if (op == 13) measure(pool[champion()], 1 + int(a * a * 64));
      else if (op == 14) scale = std::min(1.0, std::max(.01, kept ? scale * (1 + a) : scale / (1 + a / 4)));
      else if (op == 15) { if (cur.n && pool[parent].n && cur.mean() < pool[parent].mean()) { for (int j = 0; j < D; j++) cur.g[j] = clamp01(2 * pool[parent].g[j] - cur.g[j]); cur.forget(); } }
      if (stop) break; }
    if (left == start) left--; }
  return pool[champion()].g; }
double gain(const Vec& P, int kind, u64 world, int budget, u64 run) { auto q = build(kind, world); Stream r(combine(world, run)); Vec a = improveWith(P, *q, budget, r); double after = q->held(a); return after - q->held(Vec(q->size(), .5f)); }
}
int main(int c, char** v) {
  if (c == 3 && !strcmp(v[1], "selftest")) { Stream r(424242); for (int i = 0; i < atoi(v[2]); i++) { Vec P(22); for (float& x : P) x = float(r.unit()); for (int k = 0; k < 5; k++) printf("%d %d %.12f\n", i, k, gain(P, k, 4600 + i, 500, 2)); } return 0; }
  if (c < 6) return 2; const u64 secret = strtoull(v[2], 0, 10); const int W = atoi(v[3]), B = atoi(v[4]); std::ifstream f(v[1]); std::string line; std::map<std::string, std::vector<double>> seen;
  while (getline(f, line)) { std::stringstream s(line); std::string name, lin, word; s >> name >> lin; size_t at = line.find("genome="); if (at == std::string::npos || name.rfind("raw", 0) == 0) continue; Vec P; std::stringstream g(line.substr(at + 7)); while (getline(g, word, ',') && word.find('#') == std::string::npos) P.push_back(strtof(word.c_str(), 0)); if (P.size() != 22) { fprintf(stderr, "bad genome in %s\n", name.c_str()); return 3; }
    std::string key = lin + ' ' + line.substr(at, line.find('#') - at); /* worlds depend on the lineage, so the cache must too */ std::vector<double>& res = seen[key];
    if (res.empty()) for (int a = 5; a < c; a++) for (int w = 0; w < W; w++) res.push_back(gain(P, atoi(v[a]), combine(combine(secret, atoll(lin.c_str())), atoi(v[a]) * 1000000ull + w), B, 11));
    size_t i = 0; for (int a = 5; a < c; a++) for (int w = 0; w < W; w++) printf("%s %s %s %d %.8f\n", name.c_str(), lin.c_str(), v[a], w, res[i++]); fflush(stdout); }
}
