package com.guitarvault;

import java.io.IOException;
import java.io.ByteArrayInputStream;
import javax.imageio.ImageIO;
import java.util.Set;

final class ImageUploads {
    private ImageUploads() { }
    static String imageType(byte[] data) throws IOException {
        return imageType(data, 10000, 25000000);
    }
    static String imageType(byte[] data, int maxSide, long maxPixels) throws IOException {
        try (var stream = ImageIO.createImageInputStream(new ByteArrayInputStream(data))) {
            var readers = ImageIO.getImageReaders(stream);
            if (!readers.hasNext()) throw new IOException("Invalid image");
            var reader = readers.next();
            try {
                reader.setInput(stream);
                String format = reader.getFormatName().toLowerCase(java.util.Locale.ROOT);
                if (!Set.of("jpeg", "png").contains(format) || reader.getWidth(0) > maxSide
                        || reader.getHeight(0) > maxSide || (long) reader.getWidth(0) * reader.getHeight(0) > maxPixels) {
                    throw new IOException("Unsupported image");
                }
                if (reader.read(0) == null) throw new IOException("Invalid image");
                return "image/" + format;
            } finally { reader.dispose(); }
        }
    }
}
