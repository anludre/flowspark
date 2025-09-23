// frontend/next.config.mjs

/** @type {import('next').NextConfig} */
const nextConfig = {
  reactStrictMode: true,
  output: 'standalone', // ✅ добавлено для корректного билда под Docker
  experimental: {
    optimizePackageImports: [],
  },
};

export default nextConfig;
