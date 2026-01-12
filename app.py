"""
Viral TikTok Trend Generator - Streamlit Web Interface
User-friendly web interface for generating viral content
"""
import streamlit as st
import os
import json
from pathlib import Path
from typing import List

from config import Config
from analyzer import ViralTrendAnalyzer
from prompt_generator import NaturalPromptGenerator
from image_generator import HiggsFieldGenerator, MockHiggsFieldGenerator


# Page config
st.set_page_config(
    page_title="Viral TikTok Trend Generator",
    page_icon="🎬",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        background: linear-gradient(90deg, #FF0050, #00F5FF);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 2rem;
    }
    .stButton>button {
        width: 100%;
        background-color: #FF0050;
        color: white;
        font-weight: bold;
        border-radius: 10px;
        padding: 0.75rem;
    }
    .success-box {
        background-color: #D4EDDA;
        border: 1px solid #C3E6CB;
        border-radius: 5px;
        padding: 1rem;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)


def initialize_session_state():
    """Initialize session state variables"""
    if 'analysis_done' not in st.session_state:
        st.session_state.analysis_done = False
    if 'analysis_result' not in st.session_state:
        st.session_state.analysis_result = None
    if 'variations' not in st.session_state:
        st.session_state.variations = None
    if 'generated_images' not in st.session_state:
        st.session_state.generated_images = None


def main():
    """Main application"""
    initialize_session_state()

    # Header
    st.markdown('<h1 class="main-header">🎬 Viral TikTok Trend Generator</h1>', unsafe_allow_html=True)

    st.markdown("""
    <div style='text-align: center; margin-bottom: 2rem;'>
        <p style='font-size: 1.2rem;'>
            Viral TikTok trendlerini analiz et, doğal görünümlü yeni içerikler oluştur! 🚀
        </p>
        <p style='color: #666;'>
            Yapay zeka belli olmaz - gerçek fotoğraflar gibi görünür ✨
        </p>
    </div>
    """, unsafe_allow_html=True)

    # Sidebar - Settings
    with st.sidebar:
        st.header("⚙️ Ayarlar")

        use_mock = st.checkbox(
            "Mock Mode (Test için)",
            help="Gerçek API çağrıları yapmadan test et"
        )

        num_variations = st.slider(
            "Varyasyon Sayısı",
            min_value=1,
            max_value=5,
            value=3,
            help="Kaç farklı konsept oluşturulsun?"
        )

        st.markdown("---")

        st.markdown("### 📚 Nasıl Kullanılır?")
        st.markdown("""
        1. Viral slideshow görsellerini yükle (6-7 görsel)
        2. "Trend Analizi Yap" butonuna tıkla
        3. Analizi gözden geçir
        4. "Yeni İçerikler Oluştur" butonuna tıkla
        5. Görsellerini indir ve TikTok'a yükle! 🎉
        """)

        st.markdown("---")

        # API Status
        st.markdown("### 🔑 API Durumu")
        try:
            Config.validate()
            st.success("✅ API anahtarları hazır")
        except ValueError as e:
            st.error(f"❌ {e}")
            st.info("💡 .env dosyasına API anahtarlarını ekle")

    # Main content
    tab1, tab2, tab3 = st.tabs(["📤 Upload & Analiz", "🎨 Prompt'lar", "🖼️ Üretilen Görseller"])

    with tab1:
        st.header("📤 Viral Slideshow Yükle")

        uploaded_files = st.file_uploader(
            "Viral TikTok slideshow görsellerini yükle (6-7 görsel önerilir)",
            type=['png', 'jpg', 'jpeg', 'webp'],
            accept_multiple_files=True
        )

        if uploaded_files:
            st.success(f"✅ {len(uploaded_files)} görsel yüklendi")

            # Display uploaded images
            cols = st.columns(min(len(uploaded_files), 4))
            for idx, uploaded_file in enumerate(uploaded_files):
                with cols[idx % 4]:
                    st.image(uploaded_file, caption=f"Görsel {idx+1}", use_container_width=True)

            # Save uploaded files temporarily
            temp_dir = "temp_uploads"
            os.makedirs(temp_dir, exist_ok=True)

            image_paths = []
            for uploaded_file in uploaded_files:
                file_path = os.path.join(temp_dir, uploaded_file.name)
                with open(file_path, 'wb') as f:
                    f.write(uploaded_file.getbuffer())
                image_paths.append(file_path)

            st.markdown("---")

            # Analyze button
            if st.button("🔍 Trend Analizi Yap", type="primary"):
                with st.spinner("📊 Viral trend analiz ediliyor..."):
                    try:
                        analyzer = ViralTrendAnalyzer()
                        analysis = analyzer.analyze_slideshow(image_paths)

                        st.session_state.analysis_done = True
                        st.session_state.analysis_result = analysis

                        st.success("✅ Analiz tamamlandı!")

                    except Exception as e:
                        st.error(f"❌ Analiz hatası: {e}")

            # Display analysis results
            if st.session_state.analysis_done and st.session_state.analysis_result:
                st.markdown("---")
                st.subheader("📊 Analiz Sonuçları")

                analysis = st.session_state.analysis_result

                col1, col2 = st.columns(2)

                with col1:
                    st.markdown("**📝 Tema & Konsept**")
                    st.info(analysis.get('theme', 'N/A'))

                    st.markdown("**💭 Duygusal Ton**")
                    st.info(analysis.get('emotional_tone', 'N/A'))

                with col2:
                    st.markdown("**🎨 Görselleştirme Stili**")
                    style = analysis.get('style', {})
                    st.json(style)

                st.markdown("**🔥 Viral Faktörler**")
                viral_factors = analysis.get('viral_factors', [])
                for factor in viral_factors:
                    st.write(f"• {factor}")

                # Full analysis in expander
                with st.expander("🔍 Detaylı Analiz (JSON)"):
                    st.json(analysis)

    with tab2:
        st.header("🎨 Doğal Prompt Varyasyonları")

        if not st.session_state.analysis_done:
            st.info("👈 Önce viral trend'i analiz et!")

        else:
            if st.button("✨ Yeni Prompt'lar Oluştur", type="primary"):
                with st.spinner(f"🎨 {num_variations} farklı varyasyon oluşturuluyor..."):
                    try:
                        prompt_gen = NaturalPromptGenerator()
                        variations = prompt_gen.generate_variations(
                            st.session_state.analysis_result,
                            num_variations=num_variations
                        )

                        st.session_state.variations = variations
                        st.success(f"✅ {len(variations)} varyasyon oluşturuldu!")

                    except Exception as e:
                        st.error(f"❌ Prompt oluşturma hatası: {e}")

            # Display variations
            if st.session_state.variations:
                st.markdown("---")

                for variation in st.session_state.variations:
                    var_id = variation.get('variation_id', '?')
                    concept = variation.get('concept', 'N/A')
                    theme_twist = variation.get('theme_twist', 'N/A')

                    with st.expander(f"📦 Varyasyon {var_id}: {concept}", expanded=False):
                        st.markdown(f"**🎯 Konsept:** {concept}")
                        st.markdown(f"**🔄 Farklılaşma:** {theme_twist}")

                        prompts = variation.get('prompts', [])
                        st.markdown(f"**📸 {len(prompts)} Görsel Prompt'u:**")

                        for prompt_data in prompts:
                            img_num = prompt_data.get('image_number', '?')
                            main_prompt = prompt_data.get('main_prompt', 'N/A')

                            st.markdown(f"**Görsel {img_num}:**")
                            st.code(main_prompt, language="text")

    with tab3:
        st.header("🖼️ Üretilen Görseller")

        if not st.session_state.variations:
            st.info("👈 Önce prompt'ları oluştur!")

        else:
            if st.button("🎬 Görselleri Oluştur", type="primary"):
                with st.spinner("🎬 Görseller oluşturuluyor... (Bu işlem birkaç dakika sürebilir)"):
                    try:
                        if use_mock:
                            img_gen = MockHiggsFieldGenerator()
                        else:
                            img_gen = HiggsFieldGenerator()

                        generated = img_gen.batch_generate_variations(
                            st.session_state.variations,
                            output_dir=Config.OUTPUT_DIR
                        )

                        st.session_state.generated_images = generated
                        st.success("✅ Tüm görseller oluşturuldu!")

                    except Exception as e:
                        st.error(f"❌ Görsel oluşturma hatası: {e}")

            # Display generated images
            if st.session_state.generated_images:
                st.markdown("---")

                for var_name, image_paths in st.session_state.generated_images.items():
                    st.subheader(f"📦 {var_name}")

                    if image_paths:
                        cols = st.columns(min(len(image_paths), 3))
                        for idx, img_path in enumerate(image_paths):
                            with cols[idx % 3]:
                                if os.path.exists(img_path) and not img_path.endswith('.txt'):
                                    st.image(img_path, caption=f"Görsel {idx+1}", use_container_width=True)
                                else:
                                    st.info(f"Mock: {os.path.basename(img_path)}")

                    st.markdown("---")

                # Download all button
                st.markdown("### 💾 İndir")
                st.info(f"📁 Tüm görseller şu klasörde: `{Config.OUTPUT_DIR}/`")


if __name__ == '__main__':
    main()
