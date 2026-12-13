"use client";

import { useEffect, useRef } from "react";
import * as THREE from "three";
import { GLTFLoader } from "three/examples/jsm/loaders/GLTFLoader.js";
import {
  VRMLoaderPlugin,
  VRMUtils,
} from "@pixiv/three-vrm";

type Emotion =
  | "Severe Sadness"
  | "Crisis Risk"
  | "Anxiety"
  | "Neutral"
  | "Happiness"
  | string;

type NAADAvatarProps = {
  emotion?: Emotion;
  speaking?: boolean;
  listening?: boolean;
  speechText?: string;
  speechCharIndex?: number;
};

export default function NAADAvatar({
  emotion = "Neutral",
  speaking = false,
  listening = false,
  speechText = "",
  speechCharIndex = 0,
}: NAADAvatarProps) {
  const containerRef = useRef<HTMLDivElement | null>(null);

  const speakingRef = useRef(speaking);
  const listeningRef = useRef(listening);
  const emotionRef = useRef(emotion);
  const speechTextRef = useRef(speechText);
  const speechCharIndexRef = useRef(speechCharIndex);

    function updateMouth(vrm: any, time: number) {
    if (!vrm?.expressionManager) return;

    const expressionManager = vrm.expressionManager;

    const t = time * 10;

    const aa = 0.15 + Math.abs(Math.sin(t)) * 0.65;
    const ih = Math.abs(Math.sin(t * 0.73)) * 0.35;
    const ou = Math.abs(Math.sin(t * 0.51)) * 0.25;

    expressionManager.setValue("aa", aa);
    expressionManager.setValue("ih", ih);
    expressionManager.setValue("ou", ou);
  }

  useEffect(() => {
  speechTextRef.current = speechText;
}, [speechText]);

useEffect(() => {
  speechCharIndexRef.current = speechCharIndex;
}, [speechCharIndex]);

  /* --------------------------------------------------
     Keep animation state updated
  -------------------------------------------------- */

  useEffect(() => {
    speakingRef.current = speaking;
  }, [speaking]);

  useEffect(() => {
    listeningRef.current = listening;
  }, [listening]);

  useEffect(() => {
    emotionRef.current = emotion;
  }, [emotion]);

  /* --------------------------------------------------
     THREE / VRM
  -------------------------------------------------- */

  useEffect(() => {
    const container = containerRef.current;

    if (!container) return;

    let destroyed = false;
    let animationFrame = 0;

    /* ------------------------------------------------
       SCENE
    ------------------------------------------------ */

    const scene = new THREE.Scene();

    /* ------------------------------------------------
       CAMERA

       IMPORTANT:
       We use a portrait-oriented perspective camera.

       The avatar is intentionally framed around the
       head + upper body rather than the entire T-pose.
    ------------------------------------------------ */

    const camera = new THREE.PerspectiveCamera(
      30,
      1,
      0.01,
      100
    );

    camera.position.set(0, 1.55, 3.0);

    /* ------------------------------------------------
       RENDERER
    ------------------------------------------------ */

    const renderer = new THREE.WebGLRenderer({
      antialias: true,
      alpha: true,
      powerPreference: "high-performance",
    });

    renderer.setPixelRatio(
      Math.min(window.devicePixelRatio, 2)
    );

    renderer.outputColorSpace = THREE.SRGBColorSpace;

    renderer.setClearColor(0x000000, 0);

    container.appendChild(renderer.domElement);

    renderer.domElement.style.display = "block";
    renderer.domElement.style.width = "100%";
    renderer.domElement.style.height = "100%";

    /* ------------------------------------------------
       LIGHTING
    ------------------------------------------------ */

    const ambient = new THREE.AmbientLight(
      0xffffff,
      2.2
    );

    scene.add(ambient);

    const keyLight = new THREE.DirectionalLight(
      0xffffff,
      2.5
    );

    keyLight.position.set(1.5, 3, 4);

    scene.add(keyLight);

    const fillLight = new THREE.DirectionalLight(
      0xddeeff,
      1.0
    );

    fillLight.position.set(-2, 1.5, 3);

    scene.add(fillLight);

    const rimLight = new THREE.DirectionalLight(
      0xffffff,
      0.7
    );

    rimLight.position.set(0, 2, -3);

    scene.add(rimLight);

    /* ------------------------------------------------
       CLOCK
    ------------------------------------------------ */

    const clock = new THREE.Clock();

    /* ------------------------------------------------
       VRM
    ------------------------------------------------ */

    let vrm: any = null;

    const loader = new GLTFLoader();

    loader.register((parser) => {
      return new VRMLoaderPlugin(parser);
    });

    loader.load(
      "/avatars/male_avatar.vrm",

      /* ----------------------------------------------
         SUCCESS
      ---------------------------------------------- */

      (gltf) => {
        if (destroyed) return;

        const loadedVRM = gltf.userData.vrm;

        if (!loadedVRM) {
          console.error(
            "NAAD: No VRM object found."
          );

          return;
        }

        vrm = loadedVRM;

        /* --------------------------------------------
           Performance optimization
        -------------------------------------------- */

        VRMUtils.removeUnnecessaryVertices(
          gltf.scene
        );

        /* --------------------------------------------
           VRM 0.0 orientation

           DO NOT manually add another rotation here.
        -------------------------------------------- */

        VRMUtils.rotateVRM0(vrm);

        /* --------------------------------------------
           Disable frustum culling

           This prevents parts of the avatar from
           disappearing unexpectedly when we crop
           the T-pose.
        -------------------------------------------- */

        vrm.scene.traverse((object: THREE.Object3D) => {
          object.frustumCulled = false;
        });

        /* --------------------------------------------
           Add avatar to scene
        -------------------------------------------- */

        scene.add(vrm.scene);

        /* --------------------------------------------
           RESET MODEL TRANSFORM
        -------------------------------------------- */

        vrm.scene.position.set(0, 0, 0);

        vrm.scene.scale.set(1, 1, 1);

        /* --------------------------------------------
           Find actual model dimensions
        -------------------------------------------- */

        const initialBox =
          new THREE.Box3().setFromObject(
            vrm.scene
          );

        const initialSize =
          initialBox.getSize(
            new THREE.Vector3()
          );

        /* --------------------------------------------
           Normalize avatar height

           We make the complete avatar about 2.2
           Three.js units tall.

           We DON'T center the entire T-pose.
           That was causing the weird positioning
           you were seeing.
        -------------------------------------------- */

        if (initialSize.y > 0) {
          const scale =
            2.2 / initialSize.y;

          vrm.scene.scale.setScalar(scale);
        }

        /* --------------------------------------------
           Recalculate bounds after scaling
        -------------------------------------------- */

        const box =
          new THREE.Box3().setFromObject(
            vrm.scene
          );

        const size =
          box.getSize(
            new THREE.Vector3()
          );

        /* --------------------------------------------
           Put feet approximately at y = 0
        -------------------------------------------- */

        vrm.scene.position.y -= box.min.y;

        /* --------------------------------------------
           Center model horizontally.

           IMPORTANT:
           We only correct X.

           We do NOT shift Y using the whole-model
           center because that makes the face/body
           jump around.
        -------------------------------------------- */

        const centeredBox =
          new THREE.Box3().setFromObject(
            vrm.scene
          );

        const centeredCenter =
          centeredBox.getCenter(
            new THREE.Vector3()
          );

        vrm.scene.position.x -=
          centeredCenter.x;

        /* --------------------------------------------
           CAMERA TARGET

           Avatar is about 2.2 units tall.

           Face is approximately around 1.65-1.75.

           We intentionally point camera toward the
           face/upper torso.
        -------------------------------------------- */

        const faceTarget =
          new THREE.Vector3(
            0,
            1.9,
            0
          );

        camera.position.set(
          0,
          1.7,
          1.2
        );

        camera.lookAt(faceTarget);

        console.log(
          "NAAD VRM loaded successfully."
        );

        console.log(
          "NAAD avatar size:",
          size
        );

        console.log(
          "NAAD camera target:",
          faceTarget
        );
      },

      /* ----------------------------------------------
         PROGRESS
      ---------------------------------------------- */

      undefined,

      /* ----------------------------------------------
         ERROR
      ---------------------------------------------- */

      (error) => {
        console.error(
          "NAAD VRM loading failed:",
          error
        );
      }
    );

    /* ------------------------------------------------
       RESIZE
    ------------------------------------------------ */

    const resize = () => {
      if (!container) return;

      const width =
        container.clientWidth;

      const height =
        Math.max(
          container.clientHeight,
          1
        );

      camera.aspect =
        width / height;

      camera.updateProjectionMatrix();

      renderer.setSize(
        width,
        height,
        false
      );
    };

    window.addEventListener(
      "resize",
      resize
    );

    resize();

    /* ------------------------------------------------
       ANIMATION
    ------------------------------------------------ */

    const animate = () => {
      if (destroyed) return;

      animationFrame =
        requestAnimationFrame(animate);

      const delta =
        clock.getDelta();

      const elapsed =
        clock.elapsedTime;

      /* --------------------------------------------
         VRM update
      -------------------------------------------- */

      if (vrm) {
        vrm.update(delta);

        /* ------------------------------------------
           VERY subtle idle movement
        ------------------------------------------ */

        const idleRotation =
          Math.sin(elapsed * 0.7) *
          0.008;

        vrm.scene.rotation.y +=
          idleRotation * delta;

        vrm.scene.position.x =
          Math.sin(elapsed * 0.5) *
          0.002;

        /* ------------------------------------------
           EXPRESSIONS
        ------------------------------------------ */

        const expressionManager =
          vrm.expressionManager;

        if (expressionManager) {
          const setExpression = (
            name: string,
            value: number
          ) => {
            /*
             * getValue returns null if this
             * expression doesn't exist.
             */
            if (
              expressionManager.getValue(
                name
              ) !== null
            ) {
              expressionManager.setValue(
                name,
                value
              );
            }
          };

          /* ----------------------------------------
             MOUTH

             This gives us multiple mouth shapes
             instead of just opening/closing one mouth.
          ---------------------------------------- */

        //   if (speakingRef.current) {
        //     const cycle =
        //       elapsed * 7.5;

        //     const a =
        //       0.25 +
        //       Math.max(
        //         0,
        //         Math.sin(cycle)
        //       ) *
        //         0.65;

        //     const ih =
        //       Math.max(
        //         0,
        //         Math.sin(
        //           cycle + 1.7
        //         )
        //       ) *
        //       0.35;

        //     const oh =
        //       Math.max(
        //         0,
        //         Math.sin(
        //           cycle + 3.0
        //         )
        //       ) *
        //       0.45;

        //     const ou =
        //       Math.max(
        //         0,
        //         Math.sin(
        //           cycle + 4.2
        //         )
        //       ) *
        //       0.3;

        //     const ee =
        //       Math.max(
        //         0,
        //         Math.sin(
        //           cycle + 5.0
        //         )
        //       ) *
        //       0.3;

        //     setExpression("aa", a);
        //     setExpression("ih", ih);
        //     setExpression("oh", oh);
        //     setExpression("ou", ou);
        //     setExpression("ee", ee);
        //   } else {
        //     setExpression("aa", 0);
        //     setExpression("ih", 0);
        //     setExpression("oh", 0);
        //     setExpression("ou", 0);
        //     setExpression("ee", 0);
        //   }

        if (speakingRef.current) {
  updateMouth(vrm, elapsed);
} else {
  setExpression("aa", 0);
  setExpression("ih", 0);
  setExpression("oh", 0);
  setExpression("ou", 0);
  setExpression("ee", 0);
}

          /* ----------------------------------------
             BLINK

             Natural blink every few seconds.
          ---------------------------------------- */

          const blinkCycle =
            elapsed % 4.7;

          let blinkAmount = 0;

          if (
            blinkCycle > 4.48 &&
            blinkCycle < 4.66
          ) {
            const t =
              (blinkCycle - 4.48) /
              0.18;

            blinkAmount =
              Math.sin(
                t * Math.PI
              );
          }

          setExpression(
            "blink",
            blinkAmount
          );

          /* ----------------------------------------
             EMOTIONS
          ---------------------------------------- */

          const currentEmotion =
            emotionRef.current.toLowerCase();

          setExpression(
            "happy",
            currentEmotion ===
              "happiness"
              ? 0.45
              : 0
          );

          setExpression(
            "sad",
            currentEmotion ===
              "severe sadness"
              ? 0.35
              : 0
          );

          setExpression(
            "angry",
            currentEmotion ===
              "crisis risk"
              ? 0.08
              : 0
          );

          setExpression(
            "surprised",
            currentEmotion ===
              "anxiety"
              ? 0.12
              : 0
          );

          /* ----------------------------------------
             LISTENING
          ---------------------------------------- */

          setExpression(
            "relaxed",
            listeningRef.current
              ? 0.15
              : 0
          );

          /* ----------------------------------------
             Update expression system
          ---------------------------------------- */

          expressionManager.update();
        }
      }

      renderer.render(
        scene,
        camera
      );
    };

    animate();

    /* ------------------------------------------------
       CLEANUP
    ------------------------------------------------ */

    return () => {
      destroyed = true;

      cancelAnimationFrame(
        animationFrame
      );

      window.removeEventListener(
        "resize",
        resize
      );

      if (vrm) {
        scene.remove(
          vrm.scene
        );

        VRMUtils.deepDispose(
          vrm.scene
        );
      }

      renderer.dispose();

      if (
        renderer.domElement.parentElement ===
        container
      ) {
        container.removeChild(
          renderer.domElement
        );
      }
    };
  }, []);

  /* ==================================================
     UI
  ================================================== */

  return (
    <div className="flex w-full flex-col items-center">
      {/* 
        THIS is the actual avatar viewport.

        IMPORTANT:
        We deliberately make it a PORTRAIT viewport.

        This is what prevents the giant T-pose from
        taking over the whole Face page.
      */}

      <div
        ref={containerRef}
        className="
          relative
          h-[560px]
          w-[380px]
          max-w-[92vw]
          overflow-hidden
          rounded-[32px]
        "
      />

      {/* Status */}

      <div className="mt-1 text-sm text-ink-mute">
        {listening
          ? "Listening..."
          : speaking
          ? "Speaking..."
          : "NAAD"}
      </div>
    </div>
  );
}