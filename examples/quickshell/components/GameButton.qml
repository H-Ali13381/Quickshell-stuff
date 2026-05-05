import QtQuick

Rectangle {
    id: root

    property string label: "Action"
    property bool active: false
    property bool enabledState: true
    property color defaultColor: "#1a120d"
    property color hoverColor: "#2a1b12"
    property color pressedColor: "#5a311c"
    property color activeColor: "#3a2418"
    property color disabledColor: "#100c09"
    property color borderColor: "#6f4931"
    property color accentColor: "#d58a3a"
    property color textColor: "#ead8b7"
    signal activated()

    width: 116
    height: 34
    radius: 5
    color: defaultColor
    border.color: borderColor
    border.width: 1
    opacity: enabledState ? 1.0 : 0.45

    state: !enabledState ? "disabled" : (hitbox.pressed ? "pressed" : (active ? "active" : (hitbox.containsMouse ? "hover" : "default")))

    states: [
        State {
            name: "default"
            PropertyChanges { target: root; color: root.defaultColor; border.color: root.borderColor; border.width: 1 }
        },
        State {
            name: "hover"
            PropertyChanges { target: root; color: root.hoverColor; border.color: root.accentColor; border.width: 1 }
        },
        State {
            name: "pressed"
            PropertyChanges { target: root; color: root.pressedColor; border.color: root.accentColor; border.width: 2 }
        },
        State {
            name: "active"
            PropertyChanges { target: root; color: root.activeColor; border.color: root.accentColor; border.width: 1 }
        },
        State {
            name: "disabled"
            PropertyChanges { target: root; color: root.disabledColor; border.color: "#3a2a20"; border.width: 1 }
        }
    ]

    Text {
        id: buttonText
        anchors.centerIn: parent
        text: root.label
        color: root.textColor
        opacity: root.enabledState ? 1.0 : 0.55
        font.pixelSize: 13
        font.bold: true
    }

    MouseArea {
        id: hitbox
        // action-hitbox:game-button
        anchors.fill: parent
        enabled: root.enabledState
        hoverEnabled: true
        cursorShape: Qt.PointingHandCursor
        onClicked: root.activated()
    }
}
