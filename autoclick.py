import pyautogui
import time
import sys
import keyboard

# --- CONFIGURAÇÕES DE VELOCIDADE E SEGURANÇA ---
pyautogui.PAUSE = 0 
# Desativamos o FAILSAFE porque o motor de alguns jogos movimenta o cursor 
# internamente para as bordas da tela, o que desligava o bot acidentalmente.
pyautogui.FAILSAFE = False 

# --- CONFIGURAÇÕES DO BOT ---
NOME_DA_IMAGEM = 'alvo.png'
CONFIANCA = 0.8 
AREA_DE_BUSCA = None 
TECLA_ATALHO = 'f8'

# Variável de controle de estado
bot_ativo = False

def alternar_bot():
    """Liga ou desliga a execução da busca."""
    global bot_ativo
    bot_ativo = not bot_ativo
    
    if bot_ativo:
        print(f"\n[✓] Bot LIGADO. Pressione '{TECLA_ATALHO}' para pausar.")
    else:
        print(f"\n[⏸] Bot PAUSADO. Pressione '{TECLA_ATALHO}' para retomar.")

def iniciar_bot():
    print(f"Sistema iniciado. O bot está PAUSADO.")
    print(f"Pressione a tecla '{TECLA_ATALHO}' para ligar/desligar.")
    print("Para encerrar, apenas feche esta janela.")
    
    keyboard.add_hotkey(TECLA_ATALHO, alternar_bot)
    
    while True:
        try:
            if bot_ativo:
                if AREA_DE_BUSCA:
                    posicao = pyautogui.locateCenterOnScreen(
                        NOME_DA_IMAGEM, 
                        confidence=CONFIANCA, 
                        grayscale=True,
                        region=AREA_DE_BUSCA
                    )
                else:
                    posicao = pyautogui.locateCenterOnScreen(
                        NOME_DA_IMAGEM, 
                        confidence=CONFIANCA, 
                        grayscale=True
                    )
                
                if posicao is not None:
                    pyautogui.mouseDown(posicao.x, posicao.y)
                    time.sleep(0.02)
                    pyautogui.mouseUp(posicao.x, posicao.y)
                    
                    print(f"[{time.strftime('%H:%M:%S')}] Clique concluído em {posicao}!")
                    
                    # Pausa para o jogo processar a ação antes de tentar de novo
                    time.sleep(0.5) 
                
                time.sleep(0.01)
                
            else:
                # Bot pausado, poupando processamento
                time.sleep(0.1)
                
        except pyautogui.ImageNotFoundException:
            # Imagem não está na tela, segue o fluxo
            pass
        except KeyboardInterrupt:
            # Encerramento manual
            break
        except Exception as e:
            # Em vez de fechar o programa (sys.exit), agora ele mostra o erro e continua
            print(f"\n[AVISO] Erro durante a execução: {e}")
            time.sleep(2) 

if __name__ == "__main__":
    try:
        iniciar_bot()
    except Exception as erro_fatal:
        # Se um erro crítico ocorrer fora do loop, a janela não vai piscar e sumir
        print(f"\n[ERRO FATAL] O bot encontrou um problema grave: {erro_fatal}")
        input("\nPressione ENTER para fechar a janela...")