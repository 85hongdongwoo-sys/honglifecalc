QR engine for /br/gerador-qr-code-pix.html and /in/upi-qr-code-generator.html
- qrcode.js   qrcode-generator 1.4.4 by Kazuhiko Arase, MIT (LICENSE-qrcode-generator.txt), unmodified copy from npm.
- jsQR.js     jsQR 1.4.0 by Cosmo Wolfe, Apache-2.0 (LICENSE-jsQR.txt), unmodified dist/jsQR.js from npm; lazy-loaded
              only to read back the generated QR in the browser (self-check).
- hlqr-pay.js own code (Hong Life): drawing (adapted from cokr_tools hlqr.js), PNG/SVG, tiny PDF writer (JPEG page + vector QR),
              Pix BR Code (EMV MPM, CRC16-CCITT-FALSE) and UPI deep-link payload builders/parsers.
Everything runs in the browser; nothing is uploaded.
