# Mandala Maker - Sacred Geometry Engine

## Store & Identity Metadata
- **Display Name**: `mandala maker`
- **Package/Identity/Name**: `KaiOlafKetelhut.mandalamaker`
- **Package/Identity/Publisher**: `CN=88544420-228E-4D31-8839-1D4CADF99C43`
- **Package/Properties/PublisherDisplayName**: `Kai Olaf Ketelhut`
- **Package Family Name (PFN)**: `KaiOlafKetelhut.mandalamaker_qj63ffjeq4c9p`
- **Store ID**: `9N9SNF79RRK2`
- **Store Deep Link**: Available after product is live
- **Web Store URL**: Available after product is live

---

## Core Mathematical Engine
- **Base Function**: `2:::size_t.min by prime.number twin 308th`
- **Algorithm**: Sieve of Eratosthenes up to 15,000 to identify prime pairs with a difference of 2 (twin primes), locating the 308th twin prime pair (`(3821, 3823)`) to seed the radial symmetry angles, color harmonics, and coordinate scaling for sacred geometry mandala generation.
- **Memory Bounds**: Conforms to `size_t::min()` boundary constraints for high-efficiency buffer allocation.

---

## Architecture & Full Trust Remarks
- **Executable Wrapper**: Uses `MandalaMaker.exe` (Win32 desktop bridge launcher) to execute the Python core engine.
- **Restricted Capabilities**: Declares `<rescap:Capability Name="runFullTrust"/>` in `AppxManifest.xml` to allow full-trust desktop execution of the symmetry engine and local file export capabilities.
- **Code Signing**: Automatically signed during GitHub Actions CI workflow using Windows SDK `signtool.exe` and a self-signed certificate matching publisher `CN=88544420-228E-4D31-8839-1D4CADF99C43`, ensuring Partner Center compliance and eliminating code 0x80510007 format errors.
